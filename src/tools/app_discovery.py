import os
import json
import subprocess
from pathlib import Path


class AppDiscovery:
    def __init__(self):
        self.apps = {}

        self.start_menu_paths = [
            Path(os.environ.get("APPDATA", ""))
            / "Microsoft"
            / "Windows"
            / "Start Menu"
            / "Programs",

            Path(os.environ.get("PROGRAMDATA", ""))
            / "Microsoft"
            / "Windows"
            / "Start Menu"
            / "Programs"
        ]

        self.refresh()

    def refresh(self):
        self.apps.clear()

        self._discover_start_menu_apps()
        self._discover_store_apps()

        return self.apps

    def _discover_start_menu_apps(self):
        for start_menu in self.start_menu_paths:
            if not start_menu.exists():
                continue

            for shortcut in start_menu.rglob("*.lnk"):
                app_name = shortcut.stem.lower().strip()

                self.apps[app_name] = {
                    "name": shortcut.stem,
                    "type": "shortcut",
                    "target": str(shortcut)
                }

    def _discover_store_apps(self):
        powershell_command = """
        Get-StartApps |
        Select-Object Name, AppID |
        ConvertTo-Json -Compress
        """

        try:
            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    powershell_command
                ],
                capture_output=True,
                text=True,
                timeout=15,
                encoding="utf-8",
                errors="ignore",
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if result.returncode != 0:
                return

            output = result.stdout.strip()

            if not output:
                return

            store_apps = json.loads(output)

            if isinstance(store_apps, dict):
                store_apps = [store_apps]

            for app in store_apps:
                name = app.get("Name")
                app_id = app.get("AppID")

                if not name or not app_id:
                    continue

                normalized_name = name.lower().strip()

                # Don't overwrite a traditional shortcut
                if normalized_name not in self.apps:
                    self.apps[normalized_name] = {
                        "name": name,
                        "type": "windows-app",
                        "target": app_id
                    }

        except (
            subprocess.TimeoutExpired,
            json.JSONDecodeError,
            OSError
        ):
            pass

    def find_app(self, app_name):
        app_name = app_name.lower().strip()

        # Exact match first
        if app_name in self.apps:
            app = self.apps[app_name]

            return {
                "success": True,
                **app
            }

        # Partial matching
        matches = []

        for discovered_name, app_data in self.apps.items():
            if (
                app_name in discovered_name
                or discovered_name in app_name
            ):
                matches.append(
                    {
                        "key": discovered_name,
                        **app_data
                    }
                )

        if not matches:
            return {
                "success": False,
                "error": (
                    f"No installed application matching "
                    f"'{app_name}' was found."
                )
            }

        # Prefer shortest matching name
        best_match = min(
            matches,
            key=lambda match: len(match["key"])
        )

        best_match.pop("key", None)

        return {
            "success": True,
            **best_match
        }

    def list_apps(self):
        return sorted(self.apps.keys())