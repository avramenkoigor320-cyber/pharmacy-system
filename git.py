import json
from datetime import datetime

class Product:
    def __init__(self, name: str, quantity: int, expiry_year: int):
        self.name = name
        self.quantity = quantity
        self.expiry_year = expiry_year

    def to_dict(self):
        return self.__dict__

class InventorySystem:
    def __init__(self, filename='inventory.json'):
        self.filename = filename
        self.products = self.load_data()

    def load_data(self):
        try:
            with open(self.filename, 'r') as f:
                return [Product(**item) for item in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self):
        with open(self.filename, 'w') as f:
            json.dump([p.to_dict() for p in self.products], f, indent=4)

    def add_product(self, name, qty, year):

        if qty < 0 or year < 2000:
            raise ValueError("Некоректні дані товару")
        self.products.append(Product(name, qty, year))
        self.save_data()

    def check_expiry(self):
        current_year = 2025 # Актуальний рік згідно з контекстом
        expired = [p.name for p in self.products if p.expiry_year < current_year]
        return expired

# Приклад використання
if __name__ == "__main__":
    manager = InventorySystem()
    try:
        manager.add_product("Аспірин", 50, 2024)
        print(f"Протерміновані товари: {manager.check_expiry()}")
    except ValueError as e:
        print(f"Помилка: {e}")
