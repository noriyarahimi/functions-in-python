def price_calculate (price , discount):
    final_price = price - (price * discount /100)
    return final_price 
price = int(input("Enter product price:"))
discount = int(input("Enter discount percentage:"))

result = price_calculate (price, discount)
print("final price :", result)
