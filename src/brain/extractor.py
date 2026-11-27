
import json
import re


class MemoryExtractor:

    ALLOWED_CATEGORIES = {
        "user",
        "preferences",
        "education",
        "skills",
        "goals",
        "occupation",
        "favorites",
        "relationships"
    }

    def __init__(self, ai):
        self.ai = ai

    def extract(self, message):

        prompt = f"""
You are Martin's personal memory extraction system.

Identify useful, stable facts explicitly shared by the user.

Allowed categories:
- user
- preferences
- education
- skills
- goals
- occupation
- favorites
- relationships

Examples:

User: My name is Anubhav.
{{"remember": true, "category": "user",
  "key": "name", "value": "Anubhav"}}

User: I study BCA Data Science.
{{"remember": true, "category": "education",
  "key": "course", "value": "BCA Data Science"}}

User: I love Kritika. Remember that.
{{"remember": true, "category": "relationships",
  "key": "person_i_love", "value": "Kritika"}}

User: Kritika was my school friend.
{{"remember": true, "category": "relationships",
  "key": "kritika_relationship_context",
  "value": "Kritika was the user's school friend"}}

Rules:
- Extract only information explicitly stated by the user.
- Relationship facts are allowed when they describe the user's own
  relationships, feelings or experiences.
- Do not invent information about another person.
- Do not infer someone's feelings or intentions.
- Do not save hypothetical information.
- Do not save passwords, API keys or credentials.
- Do not save medical or financial information.
- Extract only one clear fact per response.
- Use short, descriptive keys.
- Preserve the meaning of the user's statement.
- Return only valid JSON.

If no useful fact exists, return:
{{"remember": false}}

User message:
{message}
"""

        try:

            response = self.ai.generate(prompt)

            # Remove Markdown code fences if present.
            response = response.strip()

            response = re.sub(
                r"^```(?:json)?\s*",
                "",
                response,
                flags=re.IGNORECASE
            )

            response = re.sub(
                r"\s*```$",
                "",
                response
            )

            # Find and decode the first JSON object.
            start = response.find("{")

            if start == -1:
                return {"remember": False}

            data, _ = json.JSONDecoder().raw_decode(
                response[start:]
            )

            if not isinstance(data, dict):
                return {"remember": False}

            if data.get("remember") is not True:
                return {"remember": False}

            category = data.get("category")
            key = data.get("key")
            value = data.get("value")

            if category not in self.ALLOWED_CATEGORIES:
                return {"remember": False}

            if not all(
                isinstance(item, str) and item.strip()
                for item in (key, value)
            ):
                return {"remember": False}

            if len(key) > 100 or len(value) > 1000:
                return {"remember": False}

            return {
                "remember": True,
                "category": category,
                "key": key.strip().lower(),
                "value": value.strip()
            }

        except Exception as error:

            print(
                f"[MEMORY EXTRACTION ERROR] {error}"
            )

            return {"remember": False}
