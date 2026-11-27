
import re


class ToolRouter:

    # ======================================
    # WEB SEARCH
    # ======================================

    def needs_web_search(self, query):

        query = query.lower()

        web_keywords = [
            "latest",
            "today",
            "current",
            "recent",
            "news",
            "weather",
            "price",
            "release",
            "version",
            "update",
            "2026"
        ]

        return any(
            keyword in query
            for keyword in web_keywords
        )

    # ======================================
    # FILE READING
    # ======================================

    def needs_file_read(self, query):

        query = query.lower().strip()

        file_actions = [
            "read",
            "open",
            "show",
            "summarize",
            "explain",
            "analyze",
            "analyse",
            "review",
            "check",
            "understand"
        ]

        file_extensions = [
            ".txt",
            ".py",
            ".pdf",
            ".docx",
            ".json",
            ".md",
            ".csv",
            ".log"
        ]

        has_action = any(
            re.search(
                rf"\b{re.escape(action)}\b",
                query
            )
            for action in file_actions
        )

        has_extension = any(
            extension in query
            for extension in file_extensions
        )

        return has_action and has_extension

    # ======================================
    # APP LAUNCH DETECTION
    # ======================================

    def needs_app_launch(self, query):

        query = query.lower().strip()

        patterns = [
            r"\bopen\b",
            r"\blaunch\b",
            r"\bstart\b",
            r"\brun\b",
            r"\bgo to\b",
            r"\bfire up\b"
        ]

        return any(
            re.search(pattern, query)
            for pattern in patterns
        )

    # ======================================
    # EXTRACT APP NAMES
    # ======================================

    def get_app_names(self, query):

        query = query.lower().strip()

        # Remove polite prefixes

        prefixes = [
            r"^(?:hey\s+)?",
            r"^(?:bro\s+)?",
            r"^(?:please\s+)?",
            r"^(?:can you\s+)?",
            r"^(?:could you\s+)?",
            r"^(?:would you\s+)?",
            r"^(?:will you\s+)?",
            r"^(?:can u\s+)?",
            r"^(?:could u\s+)?"
        ]

        changed = True

        while changed:

            changed = False

            for pattern in prefixes:

                updated = re.sub(
                    pattern,
                    "",
                    query,
                    count=1
                )

                if updated != query:
                    query = updated.strip()
                    changed = True

        # Remove command words

        query = re.sub(
            r"^(?:open|launch|start|run|go to|fire up)\s+",
            "",
            query
        )

        # Remove polite suffixes

        query = re.sub(
            r"\s+(?:for me|please|bro|thanks|thank you)$",
            "",
            query
        )

        # Split multiple applications

        app_names = re.split(
            r"\s*(?:,|&|\band\b)\s*",
            query
        )

        return [
            app.strip()
            for app in app_names
            if app.strip()
        ]

    # ======================================
    # WEBSITE LAUNCH
    # ======================================

    def needs_website_launch(self, query):

        query = query.lower()

        websites = [
            "instagram",
            "youtube",
            "github"
        ]

        return (
            any(site in query for site in websites)
            and self.needs_app_launch(query)
        )

    def get_website_name(self, query):

        query = query.lower()

        websites = [
            "instagram",
            "youtube",
            "github"
        ]

        for website in websites:

            if website in query:
                return website

        return None
