import tkinter as tk
from tkinter import ttk, messagebox


class StationeryOrderManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Stationery Order Management App")
        self.root.geometry("800x600")

        # Step 4: stationery data (prices in USD) and exchange rate
        self.stationery = {
            "Pen": 1.50,
            "Pencil": 0.75,
            "Notebook": 3.25,
            "Eraser": 0.60,
            "Ruler": 1.20,
            "Marker": 2.10,
        }
        self.exchange_rate = 83  # 1 USD = 83 INR

        self.quantity_entries = {}
        self.price_labels = {}

        self.setup_background()
        self.build_interface()

    # Step 5: Canvas background
    def setup_background(self):
        self.canvas = tk.Canvas(self.root, width=800, height=600, bg="#dbeafe",
                                highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        try:
            self.bg_image = tk.PhotoImage(file="background.png")
            self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")
        except tk.TclError:
            # background.png missing: keep the plain colour so the app still runs
            pass

    # Step 6: ttk widgets arranged with grid()
    def build_interface(self):
        frame = ttk.Frame(self.canvas, padding=20)
        self.canvas.create_window(400, 300, window=frame)

        ttk.Label(frame, text="Stationery Order Management",
                  font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=(0, 10))

        ttk.Label(frame, text="Currency:").grid(row=1, column=0, sticky="w", pady=5)
        self.currency_box = ttk.Combobox(frame, values=["USD", "INR"],
                                         state="readonly", width=10)
        self.currency_box.current(0)
        self.currency_box.grid(row=1, column=1, sticky="w", pady=5)
        self.currency_box.bind("<<ComboboxSelected>>", self.update_item_prices)

        ttk.Label(frame, text="Item", font=("Arial", 10, "bold")).grid(row=2, column=0, padx=10)
        ttk.Label(frame, text="Price", font=("Arial", 10, "bold")).grid(row=2, column=1, padx=10)
        ttk.Label(frame, text="Quantity", font=("Arial", 10, "bold")).grid(row=2, column=2, padx=10)

        # Step 7: rows built with enumerate(..., start=1); index is the grid row
        # (start=2 would skip the header row, so we offset by 2 below)
        for index, (item, price) in enumerate(self.stationery.items(), start=1):
            row = index + 2
            ttk.Label(frame, text=item).grid(row=row, column=0, sticky="w", padx=10, pady=3)
            price_label = ttk.Label(frame, text=f"${price:.2f}")
            price_label.grid(row=row, column=1, padx=10, pady=3)
            entry = ttk.Entry(frame, width=8)
            entry.grid(row=row, column=2, padx=10, pady=3)
            self.price_labels[item] = price_label
            self.quantity_entries[item] = entry

        last_row = len(self.stationery) + 3
        ttk.Button(frame, text="Place Order", command=self.place_order).grid(
            row=last_row, column=0, columnspan=3, pady=15)

    # Step 8: ternary expressions choose symbol and rate
    def update_item_prices(self, event=None):
        currency = self.currency_box.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1
        for item, price in self.stationery.items():
            self.price_labels[item].config(text=f"{symbol}{price * rate:.2f}")

    # Step 9: validate quantities with .isdigit()
    def place_order(self):
        currency = self.currency_box.get()
        symbol = "₹" if currency == "INR" else "$"
        rate = self.exchange_rate if currency == "INR" else 1

        lines = []
        total = 0
        for item, price in self.stationery.items():
            text = self.quantity_entries[item].get().strip()
            if text == "":
                continue
            if not text.isdigit():
                messagebox.showerror("Invalid quantity",
                                     f"Quantity for {item} must be a whole number.")
                return
            quantity = int(text)
            if quantity == 0:
                continue
            cost = price * rate * quantity
            total += cost
            lines.append(f"{item} x {quantity} = {symbol}{cost:.2f}")

        if not lines:
            messagebox.showwarning("Empty order", "Please enter at least one quantity.")
            return

        summary = "\n".join(lines) + f"\n\nTotal: {symbol}{total:.2f}"
        messagebox.showinfo("Order Summary", summary)


# Step 10: run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = StationeryOrderManagement(root)
    root.mainloop()