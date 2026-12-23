from tkinter import *
from tkinter import messagebox
import random
from datetime import datetime
from PIL import Image, ImageTk

root = Tk()
root.attributes('-fullscreen', True)
root.title("Restaurant Management system")

f = Frame(root, bd=10, relief=GROOVE)
f.pack(side=TOP ,fill="x")

f1 = Frame(root, bd=5, height=400, width=250, relief=RAISED)
f1.pack(side=LEFT, fill="both", expand=1)

f2 = Frame(root, bd=5, height=400, width=350, relief=RAISED)

image = Image.open('pos.jpg')
tk_image = ImageTk.PhotoImage(image.resize((300, 120)))

lbl_info = Label(f, font=('aria', 30, 'bold'), text="Restaurant Management System", image=tk_image, fg="white", bg='brown', width=1506, compound='left')
lbl_info.grid(row=0, column=0)

now = datetime.now()
localtime = now.strftime("%H:%M     %d/%m/%Y")

rand = StringVar()
date = StringVar()
cost = StringVar()
Service_Charge = StringVar()
Tax = StringVar()
Total = StringVar()

Pizza = StringVar()
Burger = StringVar()
Fries = StringVar()
Biryani = StringVar()
Sandwich = StringVar()
IceCream = StringVar()
ColdDrink = StringVar()

Pizza.set("")
Burger.set("")
Fries.set("")
Biryani.set("")
Sandwich.set("")
IceCream.set("")
ColdDrink.set("")

menu_heading = Label(f1, font=('aria', 25, 'bold'), text=" \n \tMENU", width=15, fg="brown", bd=10, anchor='w')
menu_heading.grid(row=0, column=0, columnspan=2)
lbl_pizza = Label(f1, font=('aria', 20, 'bold'), text="Pizza Rs.800", width=15, fg="blue4", bd=10, anchor='w')
lbl_pizza.grid(row=1, column=1)
txt_pizza = Entry(f1, font=('ariel', 20, 'bold'), textvariable=Pizza, bd=6, width=8, bg="misty rose", justify='left')
txt_pizza.grid(row=1, column=2)

lbl_burger = Label(f1, font=('aria', 20, 'bold'), text="Burger Rs.200", width=15, fg="blue4", bd=10, anchor='w')
lbl_burger.grid(row=2, column=1)
txt_burger = Entry(f1, font=('ariel', 20, 'bold'), textvariable=Burger, bd=6, width=8, bg="misty rose", justify='right')
txt_burger.grid(row=2, column=2)

lbl_fries = Label(f1, font=('aria', 20, 'bold'), text="Fries Rs.100", width=15, fg="blue4", bd=10, anchor='w')
lbl_fries.grid(row=3, column=1)
txt_fries = Entry(f1, font=('ariel', 20, 'bold'), textvariable=Fries, bd=6, width=8, bg="misty rose", justify='right')
txt_fries.grid(row=3, column=2)

lbl_biryani = Label(f1, font=('aria', 20, 'bold'), text="Biryani Rs.200", width=15, fg="blue4", bd=10, anchor='w')
lbl_biryani.grid(row=4, column=1)
txt_biryani = Entry(f1, font=('ariel', 20, 'bold'), textvariable=Biryani, bd=6, width=8, bg="misty rose", justify='right')
txt_biryani.grid(row=4, column=2)

lbl_sandwich = Label(f1, font=('aria', 20, 'bold'), text="Sandwich Rs.400", width=15, fg="blue4", bd=10, anchor='w')
lbl_sandwich.grid(row=5, column=1)
txt_sandwich = Entry(f1, font=('ariel', 20, 'bold'), textvariable=Sandwich, bd=6, width=8, bg="misty rose", justify='right')
txt_sandwich.grid(row=5, column=2)

lbl_ice_cream = Label(f1, font=('aria', 20, 'bold'), text="Ice Cream Rs.80", width=15, fg="blue4", bd=10, anchor='w')
lbl_ice_cream.grid(row=6, column=1)
txt_ice_cream = Entry(f1, font=('ariel', 20, 'bold'), textvariable=IceCream, bd=6, width=8, bg="misty rose", justify='right')
txt_ice_cream.grid(row=6, column=2)

lbl_cold_drink = Label(f1, font=('aria', 20, 'bold'), text="Cold Drink Rs.120", width=15, fg="blue4", bd=10, anchor='w')
lbl_cold_drink.grid(row=7, column=1)
txt_cold_drink = Entry(f1, font=('ariel', 20, 'bold'), textvariable=ColdDrink, bd=6, width=8, bg="misty rose", justify='right')
txt_cold_drink.grid(row=7, column=2)

def generate_bill():
    bill_no = str(random.randint(1500, 5000))
    rand.set(bill_no)
    date.set(localtime)

    try:
        qpizza = int(Pizza.get() or 0)
        qburger = int(Burger.get() or 0)
        qfries = int(Fries.get() or 0)
        qbiryani = int(Biryani.get() or 0)
        qsandwich = int(Sandwich.get() or 0)
        qice_cream = int(IceCream.get() or 0)
        qcold_drink = int(ColdDrink.get() or 0)

    except ValueError:
        messagebox.showerror("Error", "Please enter valid integer values for quantity.")
        return

    cost_of_pizza = qpizza * 800
    cost_of_burger = qburger * 200
    cost_of_fries = qfries * 100
    cost_of_biryani = qbiryani * 200
    cost_of_sandwich = qsandwich * 400
    cost_of_ice_cream = qice_cream * 80
    cost_of_cold_drink = qcold_drink * 120

    total_cost = cost_of_pizza + cost_of_burger + cost_of_fries + cost_of_biryani + cost_of_sandwich + cost_of_ice_cream + cost_of_cold_drink
    cost_of_meal = "Rs.", str('%.2f' % total_cost)
    pay_tax = (total_cost * 0.05)
    paid_tax = "Rs.", str('%.2f' % pay_tax)
    ser_charge = (total_cost * 0.01)
    service = "Rs.", str('%.2f' % ser_charge)
    overall = pay_tax + total_cost + ser_charge
    total_amount = "Rs.", str('%.2f' % overall)

    Service_Charge.set(service)
    cost.set(cost_of_meal)
    Tax.set(paid_tax)
    Total.set(total_amount)

    f2.pack(side=RIGHT, fill="both", expand=1)
    f2.configure(background="light yellow")

    bill_heading = Label(f2, font=('aria', 25, 'bold'), text="\n\t BILL", width=15, fg="brown",bg="light yellow", bd=10, anchor='w')
    bill_heading.grid(row=0, column=0, columnspan=2)
    lbl_bill = Label(f2, font=('aria', 18, 'bold'), text="Bill No.", bg="light yellow", width=12, bd=20, anchor='w')
    lbl_bill.grid(row=1, column=0)
    txt_bill = Entry(f2, font=('ariel', 18, 'bold'), textvariable=rand, bd=6, width=17, bg="brown", fg='white', justify='right')
    txt_bill.grid(row=1, column=1)

    lbl_date = Label(f2, font=('aria', 18, 'bold'), text="Date", bg="light yellow", width=12, bd=10, anchor='w')
    lbl_date.grid(row=2, column=0)
    txt_date = Entry(f2, font=('ariel', 18, 'bold'), textvariable=date, bd=6, width=17, bg="Pale Green1", justify='right')
    txt_date.grid(row=2, column=1)

    lbl_cost = Label(f2, font=('aria', 18, 'bold'), text="Cost", bg="light yellow", width=12, bd=10, anchor='w')
    lbl_cost.grid(row=3, column=0)
    txt_cost = Entry(f2, font=('ariel', 18, 'bold'), textvariable=cost, bd=6, width=17, bg="Pale Green1", justify='right')
    txt_cost.grid(row=3, column=1)

    lbl_service = Label(f2, font=('aria', 18, 'bold'), text="Service Charge", bg="light yellow", width=12, bd=10, anchor='w')
    lbl_service.grid(row=4, column=0)
    txt_service = Entry(f2, font=('ariel', 18, 'bold'), textvariable=Service_Charge, bd=6, width=17, bg="Pale Green1", justify='right')
    txt_service.grid(row=4, column=1)

    lbl_tax = Label(f2, font=('aria', 18, 'bold'), text="Tax", bg="light yellow", width=12, bd=10, anchor='w')
    lbl_tax.grid(row=5, column=0)
    txt_tax = Entry(f2, font=('ariel', 18, 'bold'), textvariable=Tax, bd=6, width=17, bg="Pale Green1", justify='right')
    txt_tax.grid(row=5, column=1)

    lbl_total = Label(f2, font=('aria', 18, 'bold'), text="Total", bg="light yellow", width=12, bd=10, anchor='w')
    lbl_total.grid(row=6, column=0)
    txt_total = Entry(f2, font=('ariel', 18, 'bold'), textvariable=Total, bd=6, width=17, bg="brown", fg='white', justify='right')
    txt_total.grid(row=6, column=1)

    # Save the order records in a .txt file
    with open('order_records.txt', 'a') as file:
        file.write(f'Bill No: {bill_no}\n')
        file.write(f'Date: {localtime}\n')
        if qpizza > 0:
            file.write(f'Pizza: {qpizza}\n')
        if qburger > 0:
            file.write(f'Burger: {qburger}\n')
        if qfries > 0:
            file.write(f'Fries: {qfries}\n')
        if qbiryani > 0:
            file.write(f'Biryani: {qbiryani}\n')
        if qsandwich > 0:
            file.write(f'Sandwich: {qsandwich}\n')
        if qice_cream > 0:
            file.write(f'Ice Cream: {qice_cream}\n')
        if qcold_drink > 0:
            file.write(f'Cold Drink: {qcold_drink}\n')
        file.write(f'Total Cost: Rs. {total_cost:.2f}\n\n')
        file.write('---------------------------------\n\n')

    messagebox.showinfo("Thank You", "Thank you for placing your order!")

btn_Total = Button(f1, bd=5, fg="black", font=('ariel', 16, 'bold'), width=14, text="CALCULATE BILL", bg="SteelBlue1", command=generate_bill)
btn_Total.grid(row=9, column=1, padx=10, pady=10)

btn_reset = Button(f1, bd=5, fg="black", font=('ariel', 16, 'bold'), width=10, text="RESET", bg="SteelBlue1", command=lambda: reset())
btn_reset.grid(row=9, column=2, padx=10, pady=10)

def reset():
    Pizza.set('')
    Burger.set('')
    Fries.set('')
    Biryani.set('')
    Sandwich.set('')
    IceCream.set('')
    ColdDrink.set('')
    date.set('')
    f2.pack_forget()
def thank_and_exit():
    root.destroy()  

btn_exit = Button(f1, bd=5, fg="black", font=('ariel', 16, 'bold'), width=10, text="MAIN", bg="SteelBlue1",command=thank_and_exit)
btn_exit.grid(row=9, column=3, padx=10, pady=10)

root.mainloop()
