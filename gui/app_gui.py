import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from models.product import Product
from managers.grocery_manager import GroceryManager
from utils.validators import validateInputs


class GroceryGUI:

    def __init__(self, window):

        self.manager = GroceryManager()

        self.window = window

        self.window.title("Grocery Idare etme sistemi")

        self.window.geometry("900x550")

        self.window.config(bg="#ecf0f1")

        # TOP FRAME
        topFrame = tk.Frame(
            window,
            bg="#2c3e50",
            pady=15
        )
        topFrame.pack(fill="x")

        tk.Label(
            topFrame,
            text="Product Name",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 11, "bold")
        ).grid(row=0, column=0, padx=10)

        self.nameEntry = tk.Entry(
            topFrame,
            width=20,
            font=("Arial", 11)
        )
        self.nameEntry.grid(row=0, column=1)

        tk.Label(
            topFrame,
            text="Quantity",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 11, "bold")
        ).grid(row=0, column=2, padx=10)

       
        self.qtyEntry = tk.Entry(
            topFrame,
            width=20,
            font=("Arial", 11)
        )
        self.qtyEntry.grid(row=0, column=3)

        tk.Label(
            topFrame,
            text="Price",
            bg="#2c3e50",
            fg="white",
            font=("Arial", 11, "bold")
        ).grid(row=0, column=4, padx=10)

        self.priceEntry = tk.Entry(
            topFrame,
            width=20,
            font=("Arial", 11)
        )
        self.priceEntry.grid(row=0, column=5)

        # MIDDLE FRAME
        middleFrame = tk.Frame(
            window,
            bg="#bdc3c7",
            pady=10
        )
        middleFrame.pack(fill="x")


        tk.Button(
            middleFrame,
            text="Add",
            bg="#27ae60",
            fg="white",
            width=12,
            command=self.addItem
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            middleFrame,
            text="Delete",
            bg="#e74c3c",
            fg="white",
            width=12,
            command=self.deleteItem
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            middleFrame,
            text="Update",
            bg="#3498db",
            fg="white",
            width=12,
            command=self.updateItem
        ).grid(row=0, column=2, padx=5)


        

        tk.Button(
            middleFrame,
            text="Show",
            bg="#f39c12",
            fg="white",
            width=12,
            command=self.showItems
        ).grid(row=0, column=3, padx=5)

        self.searchEntry = tk.Entry(
            middleFrame,
            width=20
        )

        self.searchEntry.grid(row=0, column=4, padx=5)

        tk.Button(
            middleFrame,
            text="Search",
            bg="#f1c40f",
            width=12,
            command=self.searchItem
        ).grid(row=0, column=5, padx=5)

        tk.Button(
            middleFrame,
            text="Save",
            bg="#2ecc71",
            fg="white",
            width=12,
            command=self.saveItems
        ).grid(row=0, column=6, padx=5)

        tk.Button(
            middleFrame,
            text="Load",
            bg="#34495e",
            fg="white",
            width=12,
            command=self.loadItems
        ).grid(row=0, column=7, padx=5)

        # TABLE
        self.tree = ttk.Treeview(
            window,
            columns=("Name", "Quantity", "Price"),
            show="headings"
        )

        self.tree.heading("Name", text="Name")
        self.tree.heading("Quantity", text="Quantity")
        self.tree.heading("Price", text="Price")

        self.tree.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    # CLEAR INPUTS
    def clearInputs(self):
        self.nameEntry.delete(0, tk.END)
        self.qtyEntry.delete(0, tk.END)
        self.priceEntry.delete(0, tk.END)

    # ADD ITEM
    def addItem(self):

        name = self.nameEntry.get()
        quantity = self.qtyEntry.get()
        price = self.priceEntry.get()

        if validateInputs(name, quantity, price):

            product = Product(
                name,
                int(quantity),
                float(price)
            )

            self.manager.addItem(product)

            self.showItems()

            self.clearInputs()

            messagebox.showinfo(
                "Success",
                "element ugurla elave edildi!"
            )

    # DELETE ITEM
    def deleteItem(self):

        name = self.nameEntry.get()

        if self.manager.deleteItem(name):

            self.showItems()

            messagebox.showinfo(
                "Success",
                "element ugurla silindi!"
            )

        else:
            messagebox.showerror(
                "Error",
                "Madde tapilmadi!"
            )

    # UPDATE ITEM
    def updateItem(self):

        name = self.nameEntry.get()
        quantity = self.qtyEntry.get()
        price = self.priceEntry.get()

        if validateInputs(name, quantity, price):

            if self.manager.updateItem(
                    name,
                    int(quantity),
                    float(price)
            ):

                self.showItems()

                messagebox.showinfo(
                    "Success",
                    "Emeliyyat ugurla yenilendi!"
                )

            else:
                messagebox.showerror(
                    "Error",
                    "Madde tapilmadi!"
                )

    # SHOW ITEMS
    def showItems(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        for item in self.manager.getAllItems():

            self.tree.insert(
                "",
                "end",
                values=(
                    item.name,
                    item.quantity,
                    item.price
                )
            )

    # SEARCH ITEM
    def searchItem(self):

        name = self.searchEntry.get()

        item = self.manager.searchItem(name)

        for row in self.tree.get_children():
            self.tree.delete(row)

        if item:

            self.tree.insert(
                "",
                "end",
                values=(
                    item.name,
                    item.quantity,
                    item.price
                )
            )

        else:
            messagebox.showerror(
                "Error",
                "Madde tapilmadi!"
            )

    # SAVE ITEM
    def saveItems(self):

        self.manager.saveToFile()

        messagebox.showinfo(
            "Success",
            "Data ugurla elave deildi!"
        )

    # LOAD ITEMS
    def loadItems(self):

        if self.manager.loadFromFile():

            self.showItems()

            messagebox.showinfo(
                "Success",
                "Data ugurla yuklendi!"
            )

        else:
            messagebox.showerror(
                "Error",
                "madde tapilmadi!"
            )