from src.memory.short_term import ShortTermMemory
from src.memory.long_term import LongTermMemory
from src.memory.debugger import MemoryDebugger


class MemoryManager:
    def __init__(self):
        self.short_term = ShortTermMemory()
        self.long_term = LongTermMemory()

    def remember(self, category, key, value, persistent=True):
        self.short_term.save(category, key, value)

        if persistent:
            self.long_term.save(category, key, value)

    def recall(self, category, key):
        value = self.short_term.load(category, key)

        if value is not None:
            return value

        return self.long_term.load(category, key)
     
    def exists(self, category, key):
        return self.recall(category, key) is not None
    
    def forget(self, category, key):
        self.short_term.delete(category, key)
        self.long_term.delete(category, key)

    def clear(self):
        self.short_term.clear()
        self.long_term.clear()

    
    def get_category(self, category):
        short_data = self.short_term.get_category(category)
        long_data = self.long_term.get_category(category)

        merged_data = dict(long_data or {})

        merged_data.update(short_data or {})

        return merged_data

    
    def delete_category(self, category):
        self.short_term.delete_category(category)
        self.long_term.delete_category(category)

    def list_categories(self):
        categories = set()

        categories.update(self.short_term.list_categories())
        categories.update(self.long_term.list_categories())

        return sorted(categories)
    
    def debug(self):
        MemoryDebugger.print_header("JARVIS MEMORY DEBUGGER")

        MemoryDebugger.print_section("SHORT TERM MEMORY")

        for category in self.short_term.list_categories():
            MemoryDebugger.print_category(
                category,
                self.short_term.get_category(category)
            )

        MemoryDebugger.print_section("LONG TERM MEMORY")

        for category in self.long_term.list_categories():
            MemoryDebugger.print_category(
                category,
                self.long_term.get_category(category)
            )

    def get_all_memories(self):
        memories = {}

        for category in self.list_categories():
            memories[category] = self.get_category(category)

        return memories