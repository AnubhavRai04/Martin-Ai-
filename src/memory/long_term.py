from src.database.manager import DatabaseManager


class LongTermMemory:
    def __init__(self):
        self.database = DatabaseManager()
        print("[ OK ] Long-Term Memory Ready")

    def save(self, category, key, value):
        self.database.save(category, key, value)

    def load(self, category, key):
        return self.database.load(category, key)

    def delete(self, category, key):
        self.database.delete(category, key)

    def clear(self):
        self.database.clear()

    def exists(self, category, key):
        return self.load(category, key) is not None    
    
    def get_category(self, category):
        return self.database.get_category(category)
    
    def delete_category(self, category):
        self.database.delete_category(category)

    def list_categories(self):
        return self.database.list_categories()
    