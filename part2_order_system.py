import copy

# Provided Data
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


# ==========================================
# Task 1 - Explore the Menu
# ==========================================
print("\n--- Task 1: Explore the Menu ---")

# Step 1: Print menu by category
categories = []
# collect all unique categories first
for mk, mv in menu.items():
    if mv["category"] not in categories:
        categories.append(mv["category"])

# print items grouped by category
for cat in categories:
    print(f"\n===== {cat} =====")
    for item_name, item_details in menu.items():
        if item_details["category"] == cat:
            price = item_details["price"]
            avail = "[Available]" if item_details["available"] else "[Unavailable]"
            # formatting length manually for neatness
            name_padded = item_name + " " * (17 - len(item_name))
            print(f"{name_padded} ₹{price:.2f}   {avail}")

# Step 2: Calculate basic menu dictionary stats
total_items = len(menu)
available_count = 0
expensive_item_name = ""
expensive_item_price = 0
cheap_items = []

for item_name, details in menu.items():
    if details["available"]:
        available_count += 1
        
    price = details["price"]
    if price > expensive_item_price:
        expensive_item_price = price
        expensive_item_name = item_name
        
    if price < 150:
        cheap_items.append((item_name, price))

print("\n--- Menu Stats ---")
print(f"Total items on menu: {total_items}")
print(f"Total available items: {available_count}")
print(f"Most expensive item: {expensive_item_name} (₹{expensive_item_price:.2f})")
print("Items under ₹150:")
for item, price in cheap_items:
    print(f" - {item} (₹{price:.2f})")


# ==========================================
# Task 2 - Cart Operations
# ==========================================
print("\n--- Task 2: Cart Operations ---")
cart = []

def add_to_cart(item_name, qty):
    # Check if item doesn't exist
    if item_name not in menu:
        print(f"Error: '{item_name}' does not exist on the menu.")
        return
        
    # Check if unavailable
    if menu[item_name]["available"] == False:
        print(f"Error: '{item_name}' is currently unavailable.")
        return
        
    # Check if it's already in the cart to update qty
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += qty
            print(f"Updated '{item_name}' quantity to {entry['quantity']}")
            return
            
    # If not in cart and passes checks, add new
    price = menu[item_name]["price"]
    cart.append({"item": item_name, "quantity": qty, "price": price})
    print(f"Added {qty}x '{item_name}' to cart.")

def remove_from_cart(item_name):
    # Loop through and remove if we find a match
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"Removed '{item_name}' from the cart.")
            return
    print(f"Error: '{item_name}' is not in the cart.")

def update_quantity(item_name, new_qty):
    """Update the quantity of an item already in the cart."""
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_qty
            print(f"Updated '{item_name}' quantity to {new_qty}.")
            return
    print(f"Error: '{item_name}' is not in the cart.")

# Simulating the requested sequence steps
add_to_cart("Paneer Tikka", 2)
print("Cart State:", cart)

add_to_cart("Gulab Jamun", 1)
print("Cart State:", cart)

add_to_cart("Paneer Tikka", 1)
print("Cart State:", cart)

add_to_cart("Mystery Burger", 1)
print("Cart State:", cart)

add_to_cart("Chicken Wings", 2)
print("Cart State:", cart)

remove_from_cart("Gulab Jamun")
print("Cart State:", cart)

# Final Order Summary
print("\n========== Order Summary ==========")
subtotal = 0
for entry in cart:
    item_name = entry["item"]
    qty = entry["quantity"]
    price = entry["price"]
    total_price = qty * price
    subtotal += total_price
    
    name_padded = item_name + " " * (17 - len(item_name))
    print(f"{name_padded} x{qty}    ₹{total_price:.2f}")

gst = subtotal * 0.05
total_payable = subtotal + gst

print("-" * 36)
print(f"Subtotal:                ₹{subtotal:.2f}")
print(f"GST (5%):                ₹ {gst:.2f}")
print(f"Total Payable:           ₹{total_payable:.2f}")
print("====================================")


# ==========================================
# Task 3 - Inventory Tracker with Deep Copy
# ==========================================
print("\n--- Task 3: Inventory Tracker & Deep Copy ---")

# Step 1: Deep copy the inventory
inventory_backup = copy.deepcopy(inventory)

# Step 2: Prove the deep copy works
inventory["Paneer Tikka"]["stock"] = 999
print("Original inventory [Paneer Tikka] stock:", inventory["Paneer Tikka"]["stock"])
print("Backup inventory [Paneer Tikka] stock:", inventory_backup["Paneer Tikka"]["stock"])

# restore it back
inventory["Paneer Tikka"]["stock"] = inventory_backup["Paneer Tikka"]["stock"]
print("(Restored inventory back to original values)")

# Step 3: Deduct cart from inventory
print("\nFulfilling Order...")
for entry in cart:
    item_name = entry["item"]
    qty_needed = entry["quantity"]
    
    current_stock = inventory[item_name]["stock"]
    
    if current_stock >= qty_needed:
        inventory[item_name]["stock"] -= qty_needed
    else:
        print(f"Warning: Not enough {item_name}. Deducting all remaining {current_stock}.")
        inventory[item_name]["stock"] -= current_stock

# Step 4: Reorder warnings loop
for item_name, details in inventory.items():
    current_stock = details["stock"]
    r_level = details["reorder_level"]
    
    if current_stock <= r_level:
        print(f"⚠ Reorder Alert: {item_name} --- Only {current_stock} unit(s) left (reorder level: {r_level})")

# Step 5: Final validation
print("\nChecking Backup vs Current:")
differs = inventory["Paneer Tikka"]["stock"] != inventory_backup["Paneer Tikka"]["stock"]
print(f"Is current inventory different from backup? {differs}")
if differs:
    print(f"Current Paneer Tikka Stock: {inventory['Paneer Tikka']['stock']}")
    print(f"Backup Paneer Tikka Stock: {inventory_backup['Paneer Tikka']['stock']}")


# ==========================================
# Task 4 - Daily Sales Log Analysis
# ==========================================
print("\n--- Task 4: Daily Sales Analysis ---")

def print_sales_stats():
    best_day = ""
    highest_rev = 0
    item_counts = {}
    
    print("Revenue per day:")
    for day, orders in sales_log.items():
        daily_total = 0
        for order in orders:
            daily_total += order["total"]
            # count items for most ordered requirement
            for single_item in order["items"]:
                if single_item in item_counts:
                    item_counts[single_item] += 1
                else:
                    item_counts[single_item] = 1
                    
        print(f" - {day}: ₹{daily_total:.2f}")
        
        # tracking the highest
        if daily_total > highest_rev:
            highest_rev = daily_total
            best_day = day

    print(f"\nBest-selling day: {best_day} (₹{highest_rev:.2f})")
    
    # find most ordered item
    most_ordered_item = ""
    most_ordered_count = 0
    for it, count in item_counts.items():
        if count > most_ordered_count:
            most_ordered_count = count
            most_ordered_item = it
    print(f"Most ordered item: {most_ordered_item} ({most_ordered_count} times)")

# Print initial stats
print_sales_stats()

# Adding the new day as requested
print("\n--- Adding New Day (2025-01-05) ---")
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

# Reprint to show stats update
print_sales_stats()

print("\n--- Numbered List of All Orders ---")
# Build a flat list of all orders first to iterate clearly
flat_orders = []
for date, order_list in sales_log.items():
    for o in order_list:
        flat_orders.append({
            "date": date,
            "id": o["order_id"],
            "total": o["total"],
            "items": o["items"]
        })

# Use enumerate as requested to print numbered list
for idx, o in enumerate(flat_orders, 1):
    items_str = ", ".join(o["items"])
    print(f"{idx}.  [{o['date']}] Order #{o['id']}  - ₹{o['total']:.2f} - Items: {items_str}")