Products = {
    "Football_jersies" : 500,
    "Football" : 1000,
    "Football_shoes" : 1500,
    "Cricket_bat" : 2000,
    "Cricket_ball" : 500
}

print("welcome to saurabh's sports shop!")
print("Here are the products we have in our shop :")
print("Football_jersies : Rs500\nFootball : Rs1000\nFootball_shoes :  Rs1500\nCricket_bat : Rs2000\nCricket_ball : 500")

order_total = 0

Product_1 = input("Enter the name of the product you want to buy :")
if Product_1 in Products:
    order_total += Products[Product_1]
    print(f"{Product_1} has been added to your order")
else:
    print(f"Orered Product {Product_1} is not avaiable in our shop")

Another_product = input("Do you want to buy something else? (Yes/no) ")
if Another_product == "Yes":
    Product_2 = input("Enter the name of the  second product you want to buy :")
    if Product_2 in Products:
        order_total += Products[Product_2]
        print(f"{Product_2} has been added to your order")
    else:
        print(f"{Product_2} is not avaiable in our shop")

print(f"your total amount is : rs{order_total}")