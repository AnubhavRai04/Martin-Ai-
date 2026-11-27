import logging
import os


class Logger:
    _logger = None

    @classmethod
    def setup(cls):
        if cls._logger:
            return

        # Create logs folder
        os.makedirs("logs", exist_ok=True)

        logger = logging.getLogger("Martin")
        logger.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s",
            datefmt="%H:%M:%S"
        )

        # Console output
        console = logging.StreamHandler()
        console.setFormatter(formatter)

        # File output
        file = logging.FileHandler("logs/martin.log", encoding="utf-8")
        file.setFormatter(formatter)

        logger.addHandler(console)
        logger.addHandler(file)

        cls._logger = logger

    @classmethod
    def info(cls, message):
        cls.setup()
        cls._logger.info(message)

    @classmethod
    def warning(cls, message):
        cls.setup()
        cls._logger.warning(message)

    @classmethod
    def error(cls, message):
        cls.setup()
        cls._logger.error(message)

    @classmethod
    def debug(cls, message):
        cls.setup()
        cls._logger.debug(message)