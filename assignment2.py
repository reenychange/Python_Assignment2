# 1️⃣ Create the function calculate_discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discounted_price = price - (price * discount_percent / 100)
        return discounted_price
    else:
        return price

# 2️⃣ Prompt the user for input
original_price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calculate final price using the function
final_price = calculate_discount(original_price, discount_percent)

# Print the final price
if discount_percent >= 20:
    print("Final price after discount: ", final_price)
else:
    print("No discount applied. Original price: ", final_price)