from tkinter import messagebox


def validateInputs(name, quantity, price):

    if name == "" or quantity == "" or price == "":
        messagebox.showwarning(
            "Warning",
            "Butun saheler teleb olunur!"
        )
        return False

    try:
        int(quantity)
        float(price)

    except:
        messagebox.showerror(
            "Error",
            "Kemiyyet tam eded olmalidir!"
        )
        return False

    return True