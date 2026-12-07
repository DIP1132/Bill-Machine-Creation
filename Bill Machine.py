
from tkinter import *
import math
import random
import os
from tkinter import messagebox


class Anubhav_Saha:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+0+0")
        self.root.title("Anubhav Saha Bill")
        self.root.resizable(False, False)

        bg_color = "#074463"


        self.bill_folder = os.path.join(os.getcwd(), "bills")
        os.makedirs(self.bill_folder, exist_ok=True)

        title = Label(
            self.root,
            text="Anubhav Saha Bill",
            bd=12,
            relief=GROOVE,
            bg=bg_color,
            fg="orange",
            font=("times new roman", 30, "bold"),
            pady=2
        )
        title.pack(fill=X)


        self.soap = IntVar()
        self.face_cream = IntVar()
        self.face_wash = IntVar()
        self.spray = IntVar()
        self.geli = IntVar()
        self.loshan = IntVar()

        self.rice = IntVar()
        self.food_oil = IntVar()
        self.daal = IntVar()
        self.wheat = IntVar()
        self.sugar = IntVar()
        self.tea = IntVar()

        self.maza = IntVar()
        self.cock = IntVar()
        self.frooti = IntVar()
        self.thumbsup = IntVar()
        self.limca = IntVar()
        self.sprite = IntVar()

        self.cosmetic_price = StringVar()
        self.grocery_price = StringVar()
        self.cold_drink_price = StringVar()

        self.cosmetic_tax = StringVar()
        self.grocery_tax = StringVar()
        self.cold_drink_tax = StringVar()

        self.c_name = StringVar()
        self.c_phone = StringVar()
        self.bill_no = StringVar()
        self.search_bill = StringVar()

        self.new_bill_number()


        F1 = LabelFrame(
            self.root,
            bd=10,
            relief=GROOVE,
            text="Customer Details",
            font=("times new roman", 15, "bold"),
            fg="gold",
            bg=bg_color
        )
        F1.place(x=0, y=80, relwidth=1)

        Label(
            F1, text="Customer Name",
            bg=bg_color, fg="orange",
            font=("times new roman", 15, "bold")
        ).grid(row=0, column=0, padx=20, pady=5)

        Entry(
            F1, width=15,
            textvariable=self.c_name,
            font="arial 15", bd=7,
            relief=SUNKEN
        ).grid(row=0, column=1, pady=5, padx=10)

        Label(
            F1, text="Phone No.",
            bg=bg_color, fg="orange",
            font=("times new roman", 15, "bold")
        ).grid(row=0, column=2, padx=20, pady=5)

        Entry(
            F1, width=15,
            textvariable=self.c_phone,
            font="arial 15", bd=7,
            relief=SUNKEN
        ).grid(row=0, column=3, pady=5, padx=10)

        Label(
            F1, text="Bill Number",
            bg=bg_color, fg="orange",
            font=("times new roman", 15, "bold")
        ).grid(row=0, column=4, padx=20, pady=5)

        Entry(
            F1, width=15,
            textvariable=self.search_bill,
            font="arial 15", bd=7,
            relief=SUNKEN
        ).grid(row=0, column=5, pady=5, padx=10)

        Button(
            F1, text="Search",
            command=self.find_bill,
            width=10, bd=7,
            font="arial 12 bold"
        ).grid(row=0, column=6, padx=10, pady=10)

        F2 = LabelFrame(
            self.root, bd=10, relief=GROOVE,
            text="Cosmetics",
            font=("times new roman", 15, "bold"),
            fg="gold", bg=bg_color
        )
        F2.place(x=5, y=180, width=325, height=380)

        cosmetics = [
            ("Bath Soap", self.soap),
            ("Face Cream", self.face_cream),
            ("Face Wash", self.face_wash),
            ("Hair Spray", self.spray),
            ("Hair Gel", self.geli),
            ("Body Lotion", self.loshan)
        ]

        for i, (name, var) in enumerate(cosmetics):
            Label(
                F2, text=name,
                font=("times new roman", 16, "bold"),
                bg=bg_color, fg="lightgreen"
            ).grid(row=i, column=0, padx=10, sticky="w")

            Entry(
                F2, width=10,
                textvariable=var,
                font=("times new roman", 16, "bold"),
                bd=5, relief=SUNKEN
            ).grid(row=i, column=1, padx=10, pady=10)

        F3 = LabelFrame(
            self.root, bd=10, relief=GROOVE,
            text="Grocery Frame",
            font=("times new roman", 15, "bold"),
            fg="gold", bg=bg_color
        )
        F3.place(x=340, y=180, width=325, height=380)

        groceries = [
            ("Rice", self.rice),
            ("Food Oil", self.food_oil),
            ("Daal", self.daal),
            ("Wheat", self.wheat),
            ("Sugar", self.sugar),
            ("Tea", self.tea)
        ]

        for i, (name, var) in enumerate(groceries):
            Label(
                F3, text=name,
                font=("times new roman", 16, "bold"),
                bg=bg_color, fg="lightgreen"
            ).grid(row=i, column=0, padx=10, sticky="w")

            Entry(
                F3, width=10,
                textvariable=var,
                font=("times new roman", 16, "bold"),
                bd=5, relief=SUNKEN
            ).grid(row=i, column=1, padx=10, pady=10)

        F4 = LabelFrame(
            self.root, bd=10, relief=GROOVE,
            text="Cold Drinks",
            font=("times new roman", 15, "bold"),
            fg="gold", bg=bg_color
        )
        F4.place(x=670, y=180, width=325, height=380)

        drinks = [
            ("Maza", self.maza),
            ("Cock", self.cock),
            ("Frooti", self.frooti),
            ("Thumbs Up", self.thumbsup),
            ("Limca", self.limca),
            ("Sprite", self.sprite)
        ]

        for i, (name, var) in enumerate(drinks):
            Label(
                F4, text=name,
                font=("times new roman", 16, "bold"),
                bg=bg_color, fg="lightgreen"
            ).grid(row=i, column=0, padx=10, sticky="w")

            Entry(
                F4, width=10,
                textvariable=var,
                font=("times new roman", 16, "bold"),
                bd=5, relief=SUNKEN
            ).grid(row=i, column=1, padx=10, pady=10)

        F5 = Frame(self.root, bd=10, relief=GROOVE)
        F5.place(x=1010, y=180, width=330, height=380)

        Label(
            F5, text="Bill Area",
            font="arial 15 bold",
            bd=7, relief=GROOVE
        ).pack(fill=X)

        scroll_y = Scrollbar(F5, orient=VERTICAL)

        self.txtarea = Text(
            F5,
            yscrollcommand=scroll_y.set,
            font=("arial", 10)
        )

        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH, expand=1)

        F6 = LabelFrame(
            self.root, bd=10, relief=GROOVE,
            text="Bill Menu",
            font=("times new roman", 15, "bold"),
            fg="gold", bg=bg_color
        )
        F6.place(x=0, y=560, relwidth=1, height=140)

        Label(
            F6, text="Total Cosmetic Price",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=0, column=0, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.cosmetic_price,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=0, column=1, padx=10, pady=1)

        Label(
            F6, text="Total Grocery Price",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=1, column=0, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.grocery_price,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=1, column=1, padx=10, pady=1)

        Label(
            F6, text="Total Cold Drinks Price",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=2, column=0, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.cold_drink_price,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=2, column=1, padx=10, pady=1)

        Label(
            F6, text="Cosmetic Tax",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=0, column=2, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.cosmetic_tax,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=0, column=3, padx=10, pady=1)

        Label(
            F6, text="Grocery Tax",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=1, column=2, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.grocery_tax,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=1, column=3, padx=10, pady=1)

        Label(
            F6, text="Cold Drinks Tax",
            bg=bg_color, fg="orange",
            font=("times new roman", 14, "bold")
        ).grid(row=2, column=2, padx=20, pady=1, sticky="w")

        Entry(
            F6, width=18,
            textvariable=self.cold_drink_tax,
            font="arial 10 bold", bd=7,
            relief=SUNKEN
        ).grid(row=2, column=3, padx=10, pady=1)

        btn_F = Frame(F6, bd=7, relief=GROOVE)
        btn_F.place(x=750, width=580, height=105)

        Button(
            btn_F, command=self.total,
            text="Total", bg="cadetblue",
            fg="orange", bd=2, pady=15,
            width=10, font="arial 14 bold"
        ).grid(row=0, column=0, padx=5, pady=7)

        Button(
            btn_F, text="Generate Bill",
            command=self.bill_area,
            bg="cadetblue", fg="orange",
            bd=2, pady=15, width=10,
            font="arial 14 bold"
        ).grid(row=0, column=1, padx=5, pady=7)

        Button(
            btn_F, text="Clear",
            command=self.clear_date,
            bg="cadetblue", fg="orange",
            bd=2, pady=15, width=10,
            font="arial 14 bold"
        ).grid(row=0, column=2, padx=5, pady=7)

        Button(
            btn_F, text="Exit",
            command=self.Exit_app,
            bg="cadetblue", fg="orange",
            bd=2, pady=15, width=10,
            font="arial 14 bold"
        ).grid(row=0, column=3, padx=5, pady=7)

        self.welcome_bill()

    def new_bill_number(self):
        while True:
            number = str(random.randint(1000, 9999))
            file_path = os.path.join(self.bill_folder, number + ".txt")

            if not os.path.exists(file_path):
                self.bill_no.set(number)
                break


    def total(self):

        try:

            variables = [
                self.soap, self.face_cream, self.face_wash,
                self.spray, self.geli, self.loshan,
                self.rice, self.food_oil, self.daal,
                self.wheat, self.sugar, self.tea,
                self.maza, self.cock, self.frooti,
                self.thumbsup, self.limca, self.sprite
            ]

            for var in variables:
                if var.get() < 0:
                    messagebox.showerror(
                        "Error",
                        "Product quantity cannot be negative!"
                    )
                    return False

            self.c_s_p = self.soap.get() * 40
            self.c_fc_p = self.face_cream.get() * 120
            self.c_fw_p = self.face_wash.get() * 60
            self.c_hs_p = self.spray.get() * 180
            self.c_hg_p = self.geli.get() * 140
            self.c_bl_p = self.loshan.get() * 180

            self.total_cosmetic_price = (
                self.c_s_p + self.c_fc_p +
                self.c_fw_p + self.c_hs_p +
                self.c_hg_p + self.c_bl_p
            )

            self.cosmetic_price.set(
                "Rs. " + str(self.total_cosmetic_price)
            )

            self.c_tax = round(
                self.total_cosmetic_price * 0.05, 2
            )

            self.cosmetic_tax.set("Rs. " + str(self.c_tax))

            self.g_r_p = self.rice.get() * 40
            self.g_f_p = self.food_oil.get() * 120
            self.g_d_p = self.daal.get() * 60
            self.g_w_p = self.wheat.get() * 180
            self.g_s_p = self.sugar.get() * 140
            self.g_t_p = self.tea.get() * 180

            self.total_grocery_price = (
                self.g_r_p + self.g_f_p +
                self.g_d_p + self.g_w_p +
                self.g_s_p + self.g_t_p
            )

            self.grocery_price.set(
                "Rs. " + str(self.total_grocery_price)
            )

            self.g_tax = round(
                self.total_grocery_price * 0.10, 2
            )

            self.grocery_tax.set("Rs. " + str(self.g_tax))

            self.d_m_p = self.maza.get() * 60
            self.d_c_p = self.cock.get() * 60
            self.d_f_p = self.frooti.get() * 50
            self.d_t_p = self.thumbsup.get() * 45
            self.d_l_p = self.limca.get() * 40
            self.d_s_p = self.sprite.get() * 60

            self.total_drinks_price = (
                self.d_m_p + self.d_c_p +
                self.d_f_p + self.d_t_p +
                self.d_l_p + self.d_s_p
            )

            self.cold_drink_price.set(
                "Rs. " + str(self.total_drinks_price)
            )

            self.d_tax = round(
                self.total_drinks_price * 0.05, 2
            )

            self.cold_drink_tax.set("Rs. " + str(self.d_tax))

            self.Total_bill = round(
                self.total_cosmetic_price +
                self.total_grocery_price +
                self.total_drinks_price +
                self.c_tax +
                self.g_tax +
                self.d_tax, 2
            )

            return True

        except Exception:
            messagebox.showerror(
                "Error",
                "Please enter valid numbers in all product fields!"
            )
            return False

    def welcome_bill(self):

        self.txtarea.delete("1.0", END)

        self.txtarea.insert(
            END, "\tWelcome Anubhav's Bill\n"
        )

        self.txtarea.insert(
            END, f"\nBill Number : {self.bill_no.get()}"
        )

        self.txtarea.insert(
            END, f"\nCustomer Name : {self.c_name.get()}"
        )

        self.txtarea.insert(
            END, f"\nPhone Number : {self.c_phone.get()}"
        )

        self.txtarea.insert(
            END, "\n==================================="
        )

        self.txtarea.insert(
            END, "\nProducts\t\tQTY\tPrice"
        )

        self.txtarea.insert(
            END, "\n==================================="
        )

    def bill_area(self):

        if self.c_name.get().strip() == "" or self.c_phone.get().strip() == "":
            messagebox.showerror(
                "Error",
                "Customer details are required!"
            )
            return

        if not self.total():
            return

        if self.Total_bill == 0:
            messagebox.showerror(
                "Error",
                "No product purchased!"
            )
            return

        self.welcome_bill()

        products = [
            ("Bath Soap", self.soap, self.c_s_p),
            ("Face Cream", self.face_cream, self.c_fc_p),
            ("Face Wash", self.face_wash, self.c_fw_p),
            ("Hair Spray", self.spray, self.c_hs_p),
            ("Hair Gel", self.geli, self.c_hg_p),
            ("Body Lotion", self.loshan, self.c_bl_p),

            ("Rice", self.rice, self.g_r_p),
            ("Food Oil", self.food_oil, self.g_f_p),
            ("Daal", self.daal, self.g_d_p),
            ("Wheat", self.wheat, self.g_w_p),
            ("Sugar", self.sugar, self.g_s_p),
            ("Tea", self.tea, self.g_t_p),

            ("Maza", self.maza, self.d_m_p),
            ("Cock", self.cock, self.d_c_p),
            ("Frooti", self.frooti, self.d_f_p),
            ("Thumbs Up", self.thumbsup, self.d_t_p),
            ("Limca", self.limca, self.d_l_p),
            ("Sprite", self.sprite, self.d_s_p)
        ]

        for name, var, price in products:
            if var.get() != 0:
                self.txtarea.insert(
                    END,
                    f"\n{name}\t\t{var.get()}\t{price}"
                )

        self.txtarea.insert(
            END,
            "\n-----------------------------------"
        )

        if self.c_tax != 0:
            self.txtarea.insert(
                END,
                f"\nCosmetic Tax\t\t\tRs. {self.c_tax}"
            )

        if self.g_tax != 0:
            self.txtarea.insert(
                END,
                f"\nGrocery Tax\t\t\tRs. {self.g_tax}"
            )

        if self.d_tax != 0:
            self.txtarea.insert(
                END,
                f"\nCold Drink Tax\t\t\tRs. {self.d_tax}"
            )

        self.txtarea.insert(
            END,
            f"\nTotal Bill\t\t\tRs. {self.Total_bill}"
        )

        self.txtarea.insert(
            END,
            "\n-----------------------------------"
        )

        self.save_bill()

    def save_bill(self):

        op = messagebox.askyesno(
            "Save Bill",
            "Do you want to save the Bill?"
        )

        if op:
            try:
                # Create folder if it does not exist
                os.makedirs(self.bill_folder, exist_ok=True)

                self.bill_data = self.txtarea.get(
                    "1.0", END
                )

                file_path = os.path.join(
                    self.bill_folder,
                    str(self.bill_no.get()) + ".txt"
                )

                with open(file_path, "w", encoding="utf-8") as f1:
                    f1.write(self.bill_data)

                messagebox.showinfo(
                    "Saved",
                    f"Bill No.: {self.bill_no.get()} saved successfully!\n\n"
                    f"Location: {file_path}"
                )

            except OSError as e:
                messagebox.showerror(
                    "Save Error",
                    f"Unable to save bill!\n{e}"
                )

    def find_bill(self):

        bill_number = self.search_bill.get().strip()

        if bill_number == "":
            messagebox.showerror(
                "Error",
                "Please enter a bill number!"
            )
            return

        file_path = os.path.join(
            self.bill_folder,
            bill_number + ".txt"
        )

        if os.path.exists(file_path):

            try:
                with open(file_path, "r", encoding="utf-8") as f1:
                    self.txtarea.delete("1.0", END)
                    self.txtarea.insert(END, f1.read())

            except OSError as e:
                messagebox.showerror(
                    "Error",
                    f"Unable to open bill!\n{e}"
                )

        else:
            messagebox.showerror(
                "Error",
                "Invalid Bill Number!"
            )

    def clear_date(self):

        op = messagebox.askyesno(
            "Clear",
            "Do you really want to clear?"
        )

        if op:

            variables = [
                self.soap, self.face_cream, self.face_wash,
                self.spray, self.geli, self.loshan,
                self.rice, self.food_oil, self.daal,
                self.wheat, self.sugar, self.tea,
                self.maza, self.cock, self.frooti,
                self.thumbsup, self.limca, self.sprite
            ]

            for var in variables:
                var.set(0)

            self.cosmetic_price.set("")
            self.grocery_price.set("")
            self.cold_drink_price.set("")

            self.cosmetic_tax.set("")
            self.grocery_tax.set("")
            self.cold_drink_tax.set("")

            self.c_name.set("")
            self.c_phone.set("")
            self.search_bill.set("")

            self.new_bill_number()

            self.welcome_bill()

    def Exit_app(self):

        op = messagebox.askyesno(
            "Exit",
            "Do you really want to exit?"
        )

        if op:
            self.root.destroy()

if __name__ == "__main__":

    root = Tk()

    obj = Anubhav_Saha(root)

    root.mainloop()
