from src.database.connection import DatabaseConnection


class DatabaseManager:
    def __init__(self):
        self.db = DatabaseConnection()
        self.db.connect()

    def save(self, category, key, value):
        query = """
        INSERT INTO memories (category, memory_key, memory_value)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
        memory_value = VALUES(memory_value)
        """

        self.db.cursor.execute(query, (category, key, value))
        self.db.connection.commit()

        print(f"[Database] Saved {category}:{key}")

    def load(self, category, key):
        query = """
        SELECT memory_value
        FROM memories
        WHERE category=%s
        AND memory_key=%s
        """

        self.db.cursor.execute(query, (category, key))

        result = self.db.cursor.fetchone()

        if result:
            return result[0]

        return None

    def delete(self, category, key):
        query = """
        DELETE FROM memories
        WHERE category=%s
        AND memory_key=%s
        """

        self.db.cursor.execute(query, (category, key))
        self.db.connection.commit()

        print(f"[Database] Deleted {category}:{key}")

    
    def get_category(self, category):
        query = """
        SELECT memory_key, memory_value
        FROM memories
        WHERE category=%s
        """

        self.db.cursor.execute(query, (category,))

        rows = self.db.cursor.fetchall()

        return {key: value for key, value in rows}
    
    def delete_category(self, category):
        query = """
        DELETE FROM memories
        WHERE category=%s
        """

        self.db.cursor.execute(query, (category,))
        self.db.connection.commit()

        print(f"[Database] Deleted category: {category}")


    def list_categories(self):
        query = """
        SELECT DISTINCT category
        FROM memories
        """

        self.db.cursor.execute(query)

        rows = self.db.cursor.fetchall()

        return [row[0] for row in rows]
    
    def clear(self):
        query = "DELETE FROM memories"

        self.db.cursor.execute(query)
        self.db.connection.commit()

        print("[Database] Cleared all memories")