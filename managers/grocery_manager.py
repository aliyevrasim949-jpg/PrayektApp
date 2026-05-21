import json
from models.product import Product

class GroceryManager:
    def __init__(self):
        self.itemsList = []

    # Add Item
    def addItem(self, product):
        for item in self.itemsList:
            if item.name.lower() == product.name.lower():
                item.quantity += product.quantity
                return

        self.itemsList.append(product)

    # Delete Item
    def deleteItem(self, name):
        for item in self.itemsList:
            if item.name.lower() == name.lower():
                self.itemsList.remove(item)
                return True

        return False

    # Update Item
    def updateItem(self, name, quantity, price):
        for item in self.itemsList:
            if item.name.lower() == name.lower():
                item.quantity = quantity
                item.price = price
                return True

        return False

    # Search Item
    def searchItem(self, name):
        for item in self.itemsList:
            if item.name.lower() == name.lower():
                return item

        return None

    # Get All Items
    def getAllItems(self):
        return self.itemsList

    # Save File
    def saveToFile(self):
        data = []

        for item in self.itemsList:
            data.append({
                "name": item.name,
                "quantity": item.quantity,
                "price": item.price
            })

        with open(
                "data/grocery_data.json",
                "w"
        ) as file:

            json.dump(data, file, indent=4)

    # Load File
    def loadFromFile(self):
        self.itemsList.clear()

        try:
            with open(
                    "data/grocery_data.json",
                    "r"
            ) as file:

                data = json.load(file)

                for item in data:
                    product = Product(
                        item["name"],
                        item["quantity"],
                        item["price"]
                    )

                    self.itemsList.append(product)

        except FileNotFoundError:
            return False

        return True