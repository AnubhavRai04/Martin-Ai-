from src.core.config import Config
from src.core.logger import Logger


class JarvisApp:
    def __init__(self):
        self.config = Config()
        self.logger = Logger()

    def start(self):
        print("=" * 45)
        print("           JARVIS AI ASSISTANT")
        print("=" * 45)
        print()

        print("[INFO] Initializing...\n")

        self.config.load()
        self.logger.start()

        print("[ OK ] Core Started")
        print()
        print("=" * 45)
        print("JARVIS ONLINE")
        print("=" * 45)