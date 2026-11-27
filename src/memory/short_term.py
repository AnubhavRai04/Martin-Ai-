class ShortTermMemory:
    def __init__(self):
        self.storage = {}

    def save(self, category, key, value):
        if category not in self.storage:
            self.storage[category] = {}

        self.storage[category][key] = value

    def load(self, category, key):
        return self.storage.get(category, {}).get(key)

    def delete(self, category, key):
        if category in self.storage:
            self.storage[category].pop(key, None)

    def clear(self):
        self.storage.clear()

    def exists(self, category, key):
        return self.load(category, key) is not None
    
    def get_category(self, category):
        return self.storage.get(category, {})
    
    def delete_category(self, category):
        self.storage.pop(category, None)

    def list_categories(self):
        return list(self.storage.keys())