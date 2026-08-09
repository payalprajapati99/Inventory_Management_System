import tkinter as tk
import sqlite3
from tkinter import ttk
from tkinter import messagebox

class InventorySystem:
    def __init__(self):
        self.root= tk.Tk()
        self.conn = sqlite3.connect("Inventory.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS products
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            quantity INTEGER,
            price REAL
        )
        """)
        self.conn.commit()


        self.root.title("Inventory Management System")
        self.root.geometry("900x600")
        self.root.configure(bg="white")


        title= tk.Label(
            self.root,
            text= "Inventory Management System",
            font= ("Arial", 22, "bold"),
            bg="navy",
            fg="white",
            pady= 10
        )
        title.pack(fill= "x")


        welcome= tk.Label(
            self.root,
            text= "Welcome! Inventory project is ready.",
            font=("Arial", 14),
            bg="white"
        )
        welcome.pack(pady= 30)


        tk.Label(self.root,text="Product Name:", bg="white",font= ("Arial", 11)).pack()
        self.product_name= tk.Entry(self.root,width= 35)
        self.product_name.pack(pady= 5)

        tk.Label(self.root,text= "Quantity:", bg= "white",font= ("Arial",11)).pack()
        self.quantity= tk.Entry(self.root,width=35)
        self.quantity.pack(pady=5)


        tk.Label(self.root,text="Price:",bg="white", font=("Arial",11)).pack()
        self.price= tk.Entry(self.root,width= 35)
        self.price.pack(pady= 5)


        tk.Button(
           self.root,
           text="Add Product",
           bg="green",
           fg="white",
           font=("Arial",11,"bold"),
           command= self.add_product
        ).pack(pady= 15)

        tk.Button(
            self.root,
            text="Update Product",
            bg="orange",
            fg="white",
            font=("Arial",11,"bold"),
            command= self.update_product
        ).pack(pady=5)

        tk.Button(
            self.root,
            text="Delete Product",
            bg="red",
            fg="white",
            font=("Arial",11,"bold"),
            command= self.delete_product
        ).pack(pady=5)


        self.product_table = ttk.Treeview(
            self.root,
            columns = ("ID","Name","Quantity","Price"),
            show = "headings",
            height = 10
        )

        self.product_table.heading("ID",text="ID")
        self.product_table.heading("Name",text="Product Name")
        self.product_table.heading("Quantity",text="Quantity")
        self.product_table.heading("Price",text="Price")

        self.product_table.column("ID",width=50)
        self.product_table.column("Name",width=200)
        self.product_table.column("Quantity",width=100)
        self.product_table.column("Price",width=100)


        self.product_table.pack(pady=20)

        self.product_table.bind("<<TreeviewSelect>>", self.get_data)


    def add_product(self):
        name = self.product_name.get()
        qty = self.quantity.get()
        price = self.price.get()

        if name ==""or qty ==""or price=="":
            messagebox.showerror("Error","All fields are required")
            return

        conn= sqlite3.connect("Inventory.db")
        cursor= conn.cursor()

        cursor.execute(
            "INSERT INTO products(name, quantity, price) VALUES (?,?,?)",
            (name,qty,price)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success","Product Added Successfully")

        self.product_name.delete(0,tk.END)
        self.quantity.delete(0,tk.END)
        self.price.delete(0,tk.END)

        self.show_products()


    def get_data(self,event= None):
         selected= self.product_table.focus()

         if not selected:
             return

         data= self.product_table.item(selected)
         row= data["values"]

         if len(row)> 0:
             self.product_name.set(row[0])
             self.quantity.set(row[1])
             self.price.set(row[2])



    def show_products(self):
        for item in self.product_table.get_children():
            self.product_table.delete(item)

        self.cursor.execute("SELECT* FROM products")
        rows= self.cursor.fetchall()

        for row in rows:
            self.product_table.insert("","end",values = row)

    def update_product(self) :
        print("Update button clicked")

    def delete_product(self):
        print("Delete button clicked")



























