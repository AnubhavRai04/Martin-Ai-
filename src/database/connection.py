
import os
import mysql.connector

from dotenv import load_dotenv

load_dotenv()


class DatabaseConnection:

    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):

        try:
            self.connection = mysql.connector.connect(
                host=os.getenv("DB_HOST", "localhost"),
                user=os.getenv("DB_USER", "root"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME", "jarvis_db")
            )

            self.cursor = self.connection.cursor()

            print("[ OK ] Connected to MySQL")

        except mysql.connector.Error as error:
            self.connection = None
            self.cursor = None

            raise RuntimeError(
                f"Database connection failed: {error}"
            ) from error

    def close(self):

        if self.cursor is not None:
            self.cursor.close()
            self.cursor = None

        if self.connection is not None:
            self.connection.close()
            self.connection = None