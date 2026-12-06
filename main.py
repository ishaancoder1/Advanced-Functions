#Part 1: Create the store's item names and stock counts
items = ["pencil", "eraser", "glue", "notebook", "pen"]
item_count = [10, 0, 6, 3, 8]

#Part 2: Pair items with stock counts into a dictionary
inventory = {item: count for item, count in zip(items, item_count)}
print("Full Inventory: ", inventory)

in_stock_items = [item for item in items if inventory[item] > 0]
print("Items in stock: ", in_stock_items)

chosen_item = input("Enter what item you want to buy: ")

if chosen_item not in inventory or chosen_item not in in_stock_items:
    print("Sorry! This item is out of stock.")
    exit()

prices = [2, 3, 5, 10, 2]
markup = int(input("Enter the amount you want the prices to be marked up: "))

marked_up_prices = list(map(lambda p: p+markup, prices))
print("Marked up prices: ", marked_up_prices)

item_index = items.index(chosen_item)
chosen_price = marked_up_prices[item_index]
print("Price of ", chosen_item, " after markup:", chosen_price)

inventory[chosen_item] = inventory[chosen_item]-1
print(chosen_item, "purchased! Remaining Stock:", inventory[chosen_item])