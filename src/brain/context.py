class ContextBuilder:
    def build(self, memories):
        context = []

        for category, values in memories.items():

            context.append(f"{category.title()}:")

            for key, value in values.items():
                context.append(f"- {key}: {value}")

            context.append("")

        return "\n".join(context)