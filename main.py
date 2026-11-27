from src.memory.manager import MemoryManager
from src.brain.brain import Brain
from src.core.logger import Logger
from config.settings import ASSISTANT_NAME, VERSION

def main():

    Logger.info("Starting Martin...")

    memory = MemoryManager()

    memory.remember("user", "name", "Anubhav", persistent=True)
    memory.remember("preferences", "ide", "VS Code", persistent=True)
    memory.remember("preferences", "theme", "Dark", persistent=True)

    brain = Brain(memory)

    print("=" * 50)
    print(f"{ASSISTANT_NAME} AI Assistant v{VERSION}")
    print("Type 'exit' to quit.")
    print("=" * 50)

    Logger.info("Brain initialized successfully.")

    while True:
        user = input("\nYou: ")

        if user.lower() == "exit":
            print("Martin: Goodbye! 👋")
            break

        reply = brain.think(user)

        print(f"\nMartin: {reply}")


if __name__ == "__main__":
    main()