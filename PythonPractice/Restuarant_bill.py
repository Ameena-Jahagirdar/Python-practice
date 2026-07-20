print("===== Welcome to Rasberry Restaurant =====")

customer = input("Enter your name: ")

burger = int(input("Enter Burger price: "))
pizza = int(input("Enter Pizza price: "))
cold_drink = int(input("Enter Cold Drink price: "))

total = burger + pizza + cold_drink

gst = total * 0.05
final_bill = total + gst

print("\n========== BILL ==========")
print("Customer Name :", customer)
print("Food Total    :", total)
print("GST (5%)      :", gst)
print("Final Bill    :", final_bill)

if final_bill >= 1000:
    discount = final_bill * 0.10
    final_bill = final_bill - discount
    print("Discount (10%):", discount)
    print("Amount to Pay :", final_bill)
else:
    print("No Discount Applied")
    print("Amount to Pay :", final_bill)

print("==========================")
print("Thank You! Visit Again.")