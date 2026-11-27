class MemoryDebugger:
    @staticmethod
    def print_header(title):
        print("\n" + "=" * 50)
        print(title.center(50))
        print("=" * 50)

    @staticmethod
    def print_section(title):
        print(f"\n{title}")
        print("-" * len(title))

    @staticmethod
    def print_category(category, data):
        print(f"\n{category}")

        if not data:
            print("  (empty)")
            return

        for key, value in data.items():
            print(f"  └── {key} = {value}")