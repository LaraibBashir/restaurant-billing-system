# Restaurant Billing System

**A Python desktop app that takes an order, calculates the bill and keeps a record of it.**

One of my first university projects, written with two classmates for Programming Fundamentals. It turns variables, functions, exceptions and file handling into something a cashier could use.

**Status:** completed academic project for Programming Fundamentals (SWE-102L), 1st semester.

**Stack:** Python · Tkinter · Pillow

![Bill calculated for an order](docs/screenshots/bill.png)

## Features

- Welcome screen that opens the order window
- Quantity fields for seven menu items
- Bill with number, date, cost, service charge, tax and total
- Error message when a quantity is not a whole number
- Each order appended to `order_records.txt`

| Order screen | Saved records |
|---|---|
| ![Menu with quantity fields](docs/screenshots/menu.png) | ![Order records text file](docs/screenshots/order-records.png) |

## How a bill is calculated

```
cost    = sum of (quantity × price)
tax     = 5% of cost
service = 1% of cost
total   = cost + tax + service
```

For the order pictured (5 fries, 6 sandwiches, 4 cold drinks): 500 + 2,400 + 480 = Rs 3,380. Adding tax of 169.00 and service of 33.80 gives **Rs 3,582.80**.

## Concepts applied

| Concept | Where |
|---|---|
| Functions and event handling | Button callbacks such as `generate_bill` and `reset` |
| Exception handling | `try` / `except ValueError` around the quantities |
| File handling | Appending each order to a text file |
| Classes | The welcome window |
| Running another program | The welcome screen starts `main.py` with `subprocess` |

## Setup

**You need:** Windows and Python 3 with Tkinter, which the standard installer includes.

```bash
git clone https://github.com/LaraibBashir/restaurant-billing-system.git
cd restaurant-billing-system
pip install pillow
python "home page.py"
```

Run it from the project folder, because images are loaded by relative path. On Linux the bill panel fails: the colour name `Pale Green1` is not recognised there and should be `PaleGreen1`.

## Known limitations

- Prices are written into the code twice, in the label and in the calculation.
- Negative quantities are accepted, and an empty order still produces a bill.
- Bill numbers are random, so two orders can share one.
- The time on the bill is when the window opened, not when the order was placed.
- The saved record holds the cost before tax and service charge.

## What I would change

<!-- CONFIRM: drafted from the code, not from your own words. Rewrite in your voice before publishing. -->

A single dictionary of items and prices could generate the labels, the fields and the total in a few lines. At the time I wrote each one out by hand; seeing why that is hard to maintain was the most useful lesson of the project.

## Team

Group project at Sir Syed University of Engineering & Technology, Karachi, supervised by Engr. Sonish Aslam, January 2024.

| Member | Contribution |
|---|---|
| **Laraib Bashir** | Interface design |
| Sahar Shakoor | Menu and bill |
| Rohma Sarfaraz | File handling |
