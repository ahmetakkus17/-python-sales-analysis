import statistics

sales = [
    1200, 1500, 1100, 1800, 2100,
    1700, 1900, 1300, 1600, 2200
]

average_sales = statistics.mean(sales)
maximum_sales = max(sales)
minimum_sales = min(sales)

print("Sales Analysis")
print("----------------")
print(f"Average sales: {average_sales:.2f} TL")
print(f"Maximum sales: {maximum_sales} TL")
print(f"Minimum sales: {minimum_sales} TL")

if average_sales >= 1600:
    print("Result: Sales performance is good.")
else:
    print("Result: Sales performance needs improvement.")