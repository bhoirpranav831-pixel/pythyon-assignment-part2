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




## TASK-1 = EXPLORE THE MENU

## GROUP BY CATEGORY
categories = sorted({details['category'] for details in menu.values()})

for cat in categories:
    print(f"===== {cat} =====")

    for name, info in menu.items():
        if info['category'] == cat:
            status = "Available" if info['available'] else "Unavailable"
            print(f"{name:<15} ₹{info['price']:>7.2f}   [{status}]")

print("="*30)

## TOTAL NUMBER OF ITEMS
total_items = len(menu)
print(f"Total Items: {total_items}")

## TOTAL NUMBER OF AVAILABLE ITEMS
available_count = sum(1 for item in menu.values() if item['available'])
print(f"Available:   {available_count}")

## MOST EXPENSIVE ITEM
most_expensive_name = max(menu, key=lambda value: menu[value]['price'])
max_price = menu[most_expensive_name]['price']
print(f"most expensive item: {most_expensive_name} (₹{max_price})")

## ITEMS UNDER 150
cheap_items = {level: v['price'] for level, v in menu.items() if v['price'] < 150}
print(f"price under (<₹150):")
for name, price in cheap_items.items():
    print(f"- {name} (₹{price})")




## TASK-2 = CART OPERATION

cart = [] 

## ADDING ITEMS IN CART

def add_to_cart(item_name, quantity):
    if item_name not in menu:
        print("Error:", item_name, "does not exist in the menu.")
        return
    
    if menu[item_name]["available"] == False:
        print("Error:", item_name, "is currently unavailable.")
        return

## CHECKING ITEMS IS ALREADY IN CART OR NOT

    for entry in cart:
        if entry["item"] == item_name:
            # updating quantity instead of adding new entry
            entry["quantity"] = entry["quantity"] + quantity   # not using += on purpose
            # print("updated existing item")  # debug line I used earlier
            return

## IF NOT FOUND ADD NEW
    new_item = {
        "item": item_name,
        "quantity": quantity,
        "price": menu[item_name]["price"]
    }

    cart.append(new_item)

## REMOVING ITEM 
def remove_from_cart(item_name):
    global cart   
    found = False
    for entry in cart:
        if entry["item"] == item_name:
            found = True
            break

    if found:
        new_cart = []
        for entry in cart:
            if entry["item"] != item_name:
                new_cart.append(entry)

        cart = new_cart  
    else:
        print("Error:", item_name, "is not in your cart.")

## UPDATING CART 

def update_quantity(item_name, new_quantity):
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_quantity
            return

    print("Error:", item_name, "not found in cart. Cannot update quantity.")


## ADDING ITEMS

print("1. Add Paneer Tikka x2")
add_to_cart("Paneer Tikka", 2)

print("2. Add Gulab Jamun x1")
add_to_cart("Gulab Jamun", 1)

print("3. Add Paneer Tikka x1 (should update)")
add_to_cart("Paneer Tikka", 1)

print("4. Try adding something random")
add_to_cart("Mystery Burger", 1)

print("5. Try adding Chicken Wings")
add_to_cart("Chicken Wings", 1)


print("6. Remove Gulab Jamun")
remove_from_cart("Gulab Jamun")

print("Current Cart:", cart, "\\total")


## ORDER SUMMARY

print("========== Order Summary ==========")

subtotal = 0

for entry in cart:
    qty = entry["quantity"]
    price = entry["price"]

    item_total = qty * price
    subtotal = subtotal + item_total   # again avoiding +=

    print(entry["item"], " quantity", qty, "   ₹" + str(round(item_total, 2)))

gst = subtotal * 0.05

total_payable = subtotal + gst

print("-" * 36)

print("Subtotal: ₹" + str(round(subtotal, 2)))
print("GST (5%): ₹" + str(round(gst, 2)))
print("Total Payable: ₹" + str(round(total_payable, 2)))

print("====================================")






## TASK-3 = INVENTORY TRACKER WITH DEEP COPY

import copy

## CREAT DEEP COPY OF INVENTORY

inventory_backup = copy.deepcopy(inventory)


## DEMONSTRATE DEEP COPY WORK
print("--- Deep Copy Demonstration ---")
original_stock = inventory["Paneer Tikka"]["stock"]
inventory["Paneer Tikka"]["stock"] = 999  

print("Modified Inventory (Paneer Tikka):", inventory["Paneer Tikka"]["stock"])
print("Backup Inventory (Paneer Tikka):  ", inventory_backup["Paneer Tikka"]["stock"])

## RESTORE TO ORIGNAL STATE BEFORE CONTINUE
inventory["Paneer Tikka"]["stock"] = original_stock
print("Inventory restored to original state.\n")


## WARNING FOR STOCK IS NOT AVAILABLE
print("--- Processing Order Fulfillment ---")

for entry in cart:
    item_name = entry["item"]
    qty = entry["quantity"]

## checking if item exists

    if item_name in inventory:

        current_stock = inventory[item_name]["stock"]

        if current_stock >= qty:
            inventory[item_name]["stock"] = current_stock - qty
        else:
            print("⚠ Warning:", item_name, "doesn't have enough stock.",
                  "Needed", qty, "but only", current_stock, "available.")
            inventory[item_name]["stock"] = 0
    else:
        print("Item not found in inventory:", item_name)


## CHECKING FOR LOW STOCK
print("--- Inventory Alerts ---")

for name in inventory:
    details = inventory[name]

    stock = details["stock"]
    reorder_level = details["reorder_level"]

    # alert if low
    if stock <= reorder_level:
        print("⚠ Reorder Alert:", name, 
              "— Only", stock, "unit(s) left (reorder level:", reorder_level, ")")
    else:
        print(name, "is fine")  

## FINAL CHECK
print("--- Final Integrity Check ---")

print("Inventory (After deductions):")
print(inventory)

print("Inventory Backup (Original untouched state):")
print(inventory_backup)



##PART-4 =  DAILY SALES LOG ANALYSIS

## REVENUE PER DAY

def analyze_sales(log):

    daily_revenue = {}
    item_counts = {}

    for date in log:
        orders = log[date]
        total = 0  
        for order in orders:
            total=+ order["total"]

            for item in order["items"]:
                if item in item_counts:
                    item_counts[item] = item_counts[item] + 1
                else:
                    item_counts[item] = 1

        daily_revenue[date] = total
    return daily_revenue, item_counts

revenue_stats, item_stats = analyze_sales(sales_log)
print("--- total Revenue Per Day ---")

for d in revenue_stats:
    print(d + ": ₹" + str(round(revenue_stats[d], 2)))

## ADDING NEW DAY
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

revenue_stats, item_stats = analyze_sales(sales_log)
print("--- Updated Revenue Per Day ---")
for d in sorted(revenue_stats):
    print(d + ": ₹" + str(round(revenue_stats[d], 2)))

## BEST SELLING DAY
best_day = None
best_val = -1   # using -1 so first value always replaces

for d in revenue_stats:
    if revenue_stats[d] > best_val:
        best_val = revenue_stats[d]
        best_day = d


## MOST ORDER ITEM
top_item = None
top_count = 0

for it in item_stats:
    if item_stats[it] > top_count:
        top_count = item_stats[it]
        top_item = it

print("Best-selling day:", best_day, "(₹" + str(round(best_val, 2)) + ")")
print("Most ordered item:", top_item, "(Appeared in " + str(top_count) + " orders)")

## COMPLET ORDER HISTORY

print("--- Complete Order History ---")

all_orders = []

for date in sorted(sales_log.keys()):
    for order in sales_log[date]:
        all_orders.append((date, order))
for i, (date, order) in enumerate(all_orders, 1):
    items_text = ""
    for x in order["items"]:
        if items_text == "":
            items_text = x
        else:
            items_text = items_text + ", " + x
    print(str(i) + ". [" + date + "] Order #" + str(order["order_id"]) +
          "  — ₹" + str(round(order["total"], 2)) +
          " — Items: " + items_text)

