
import subprocess
import webbrowser
import re

from src.tools.app_discovery import AppDiscovery


class AppLauncher:

    def __init__(self):

        # Built-in Windows applications
        self.apps = {
            "calculator": "calc.exe",
            "notepad": "notepad.exe",
            "file explorer": "explorer.exe",
            "explorer": "explorer.exe",
            "command prompt": "cmd.exe",
            "cmd": "cmd.exe"
        }

        # Known websites
        self.websites = {
            "instagram": "https://www.instagram.com",
            "youtube": "https://www.youtube.com",
            "github": "https://github.com",
            "google": "https://www.google.com",
            "reddit": "https://www.reddit.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://www.twitter.com",
            "x": "https://www.x.com",
            "linkedin": "https://www.linkedin.com"
        }

        # Discover installed applications
        self.discovery = AppDiscovery()

    def open(self, target_name):

        target_name = target_name.lower().strip()

        # 1. Built-in Windows applications

        if target_name in self.apps:

            try:
                subprocess.Popen(self.apps[target_name])

                return {
                    "success": True,
                    "target": target_name,
                    "source": "built-in-app"
                }

            except Exception as error:
                return {
                    "success": False,
                    "target": target_name,
                    "error": str(error)
                }

        # 2. Installed applications

        discovered = self.discovery.find_app(target_name)

        if discovered["success"]:

            try:
                app_type = discovered["type"]
                target = discovered["target"]

                if app_type == "shortcut":

                    subprocess.Popen(
                        target,
                        shell=True
                    )

                elif app_type == "windows-app":

                    subprocess.Popen([
                        "explorer.exe",
                        f"shell:AppsFolder\\{target}"
                    ])

                else:
                    return {
                        "success": False,
                        "target": target_name,
                        "error": f"Unknown application type: {app_type}"
                    }

                return {
                    "success": True,
                    "target": discovered["name"],
                    "source": app_type
                }

            except Exception as error:

                return {
                    "success": False,
                    "target": target_name,
                    "error": str(error)
                }

        # 3. Known websites

        if target_name in self.websites:

            try:
                webbrowser.open(self.websites[target_name])

                return {
                    "success": True,
                    "target": target_name,
                    "source": "website"
                }

            except Exception as error:

                return {
                    "success": False,
                    "target": target_name,
                    "error": str(error)
                }

        # 4. Direct URLs and domains

        url = self._extract_url(target_name)

        if url:

            try:
                webbrowser.open(url)

                return {
                    "success": True,
                    "target": target_name,
                    "source": "direct-url"
                }

            except Exception as error:

                return {
                    "success": False,
                    "target": target_name,
                    "error": str(error)
                }

        # 5. Nothing found

        return {
            "success": False,
            "target": target_name,
            "error": (
                f"Could not find an installed app, "
                f"known website, or valid URL matching "
                f"'{target_name}'."
            )
        }

    def _extract_url(self, target):

        target = target.strip()

        # Complete HTTP or HTTPS URL
        if target.startswith(("http://", "https://")):
            return target

        # Domain name
        domain_pattern = (
            r"^(?:www\.)?"
            r"[a-zA-Z0-9-]+"
            r"(?:\.[a-zA-Z0-9-]+)+"
            r"(?:/[^\s]*)?$"
        )

        if re.match(domain_pattern, target):
            return f"https://{target}"

        return None
