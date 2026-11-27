
class MemoryEngine:

    def __init__(self, memory):
        self.memory = memory

    def retrieve(self, question):

        question = (
            question.lower()
            .replace("_", " ")
            .strip()
        )

        memories = self.memory.get_all_memories()

        relevant = {}

        # ======================================
        # RELATIONSHIP QUESTION DETECTION
        # ======================================

        relationship_questions = [
            "who do i love",
            "who i love",
            "person i love",
            "who is the person i love",
            "who is my love",
            "who do i like",
            "who am i in love with",
            "who is my crush",
            "who is kritika",
            "tell me about kritika",
            "what do you know about kritika",
            "what did i tell you about kritika"
        ]

        asks_about_relationship = any(
            phrase in question
            for phrase in relationship_questions
        )

        if asks_about_relationship:

            for category, data in memories.items():

                if not isinstance(data, dict):
                    continue

                for key, value in data.items():

                    normalized_key = (
                        str(key)
                        .lower()
                        .replace("_", " ")
                    )

                    normalized_value = str(value).lower()

                    relationship_key = any(
                        term in normalized_key
                        for term in [
                            "love",
                            "relationship",
                            "crush",
                            "romantic",
                            "kritika"
                        ]
                    )

                    relationship_category = (
                        category.lower() == "relationships"
                    )

                    if (
                        relationship_category
                        or relationship_key
                        or "kritika" in normalized_value
                    ):

                        relevant.setdefault(category, {})
                        relevant[category][key] = value

            if relevant:
                return relevant

        # ======================================
        # NORMAL MEMORY MATCHING
        # ======================================

        question_words = set(question.split())

        for category, data in memories.items():

            if not isinstance(data, dict):
                continue

            for key, value in data.items():

                normalized_key = (
                    str(key)
                    .lower()
                    .replace("_", " ")
                )

                normalized_value = str(value).lower()

                key_words = set(normalized_key.split())
                value_words = set(normalized_value.split())

                if (
                    normalized_key in question
                    or normalized_value in question
                    or key_words.intersection(question_words)
                    or value_words.intersection(question_words)
                ):

                    relevant.setdefault(category, {})
                    relevant[category][key] = value

        return relevant
