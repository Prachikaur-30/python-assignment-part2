# Part 2: Data Structures

## Assignment Overview
A **Restaurant Menu & Order Management System** built entirely using Python's core data structures — lists, dictionaries, and nested combinations of both. Covers menu exploration, cart operations, inventory tracking with deep copy, and daily sales analysis.

## Concepts Covered
1. **Menu Exploration** — Looping through nested dictionaries, grouping by category, computing stats
2. **Cart Operations** — Adding, removing, and updating items in a list of dictionaries; order summary with GST
3. **Inventory Tracking** — Deep copy with `copy.deepcopy()`, stock deduction, reorder alerts
4. **Sales Log Analysis** — Revenue per day, best-selling day, most ordered item, `enumerate` for numbered output

## File Structure
```
├── part2_order_system.py   # Main Python script with all 4 tasks
└── README.md               # This file
```

## How to Run
```bash
python part2_order_system.py
```

## Requirements
- Python 3.6+
- No external libraries needed (uses built-in `copy` module)

## Execution Output

```
--- Task 1: Explore the Menu ---

===== Starters =====
Paneer Tikka      ₹180.00   [Available]
Chicken Wings     ₹220.00   [Unavailable]
Veg Soup          ₹120.00   [Available]

===== Mains =====
Butter Chicken    ₹320.00   [Available]
Dal Tadka         ₹180.00   [Available]
Veg Biryani       ₹250.00   [Available]
Garlic Naan       ₹40.00   [Available]

===== Desserts =====
Gulab Jamun       ₹90.00   [Available]
Rasgulla          ₹80.00   [Available]
Ice Cream         ₹110.00   [Unavailable]

--- Menu Stats ---
Total items on menu: 10
Total available items: 8
Most expensive item: Butter Chicken (₹320.00)
Items under ₹150:
 - Veg Soup (₹120.00)
 - Garlic Naan (₹40.00)
 - Gulab Jamun (₹90.00)
 - Rasgulla (₹80.00)
 - Ice Cream (₹110.00)

--- Task 2: Cart Operations ---
Added 2x 'Paneer Tikka' to cart.
Cart State: [{'item': 'Paneer Tikka', 'quantity': 2, 'price': 180.0}]
Added 1x 'Gulab Jamun' to cart.
Cart State: [{'item': 'Paneer Tikka', 'quantity': 2, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Updated 'Paneer Tikka' quantity to 3
Cart State: [{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Error: 'Mystery Burger' does not exist on the menu.
Cart State: [{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Error: 'Chicken Wings' is currently unavailable.
Cart State: [{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}, {'item': 'Gulab Jamun', 'quantity': 1, 'price': 90.0}]
Removed 'Gulab Jamun' from the cart.
Cart State: [{'item': 'Paneer Tikka', 'quantity': 3, 'price': 180.0}]

========== Order Summary ==========
Paneer Tikka      x3    ₹540.00
------------------------------------
Subtotal:                ₹540.00
GST (5%):                ₹ 27.00
Total Payable:           ₹567.00
====================================

--- Task 3: Inventory Tracker & Deep Copy ---
Original inventory [Paneer Tikka] stock: 999
Backup inventory [Paneer Tikka] stock: 10
(Restored inventory back to original values)

Fulfilling Order...

Checking Backup vs Current:
Is current inventory different from backup? True
Current Paneer Tikka Stock: 7
Backup Paneer Tikka Stock: 10

--- Task 4: Daily Sales Analysis ---
Revenue per day:
 - 2025-01-01: ₹790.00
 - 2025-01-02: ₹560.00
 - 2025-01-03: ₹960.00
 - 2025-01-04: ₹570.00

Best-selling day: 2025-01-03 (₹960.00)
Most ordered item: Garlic Naan (5 times)

--- Adding New Day (2025-01-05) ---
Revenue per day:
 - 2025-01-01: ₹790.00
 - 2025-01-02: ₹560.00
 - 2025-01-03: ₹960.00
 - 2025-01-04: ₹570.00
 - 2025-01-05: ₹750.00

Best-selling day: 2025-01-03 (₹960.00)
Most ordered item: Garlic Naan (6 times)

--- Numbered List of All Orders ---
1.  [2025-01-01] Order #1  - ₹220.00 - Items: Paneer Tikka, Garlic Naan
2.  [2025-01-01] Order #2  - ₹210.00 - Items: Gulab Jamun, Veg Soup
3.  [2025-01-01] Order #3  - ₹360.00 - Items: Butter Chicken, Garlic Naan
4.  [2025-01-02] Order #4  - ₹220.00 - Items: Dal Tadka, Garlic Naan
5.  [2025-01-02] Order #5  - ₹340.00 - Items: Veg Biryani, Gulab Jamun
6.  [2025-01-03] Order #6  - ₹260.00 - Items: Paneer Tikka, Rasgulla
7.  [2025-01-03] Order #7  - ₹570.00 - Items: Butter Chicken, Veg Biryani
8.  [2025-01-03] Order #8  - ₹130.00 - Items: Garlic Naan, Gulab Jamun
9.  [2025-01-04] Order #9  - ₹300.00 - Items: Dal Tadka, Garlic Naan, Rasgulla
10.  [2025-01-04] Order #10  - ₹270.00 - Items: Paneer Tikka, Gulab Jamun
11.  [2025-01-05] Order #11  - ₹490.00 - Items: Butter Chicken, Gulab Jamun, Garlic Naan
12.  [2025-01-05] Order #12  - ₹260.00 - Items: Paneer Tikka, Rasgulla
```