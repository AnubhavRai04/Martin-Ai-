
class IntentRouter:

    def classify(self, query):
        query = query.lower().strip()

        if not query:
            return "empty"

        # FILE REQUESTS
        file_phrases = [
            "read file",
            "open file",
            "summarize file",
            "summarise file",
            "summarize this file",
            "summarise this file",
            "read this pdf",
            "summarize this pdf",
            "summarise this pdf"
        ]

        if any(phrase in query for phrase in file_phrases):
            return "file"

        # APPLICATION LAUNCHER
        launch_words = ("open", "launch", "start", "run")

        if query.startswith(launch_words):
            return "launcher"

        # WEB SEARCH
        web_phrases = [
            "latest news",
            "current news",
            "today's news",
            "weather today",
            "current weather",
            "latest version",
            "current price",
            "stock price",
            "news today",
            "search the web",
            "search online",
            "look up online"
        ]

        if any(phrase in query for phrase in web_phrases):
            return "web"

        # GREETINGS
        greeting_phrases = [
            "hi",
            "hello",
            "hey",
            "yo",
            "sup",
            "what's up",
            "whats up",
            "how are you",
            "how's it going",
            "hows it going",
            "how are things",
            "good morning",
            "good afternoon",
            "good evening"
        ]

        for phrase in greeting_phrases:
            if (
                query == phrase
                or query.startswith(phrase + " ")
                or query.startswith(phrase + ",")
                or query.startswith(phrase + "!")
                or query.startswith(phrase + "?")
            ):
                return "greeting"

        return "llm"
