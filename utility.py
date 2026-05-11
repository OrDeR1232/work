units = float(input("Enter units: "))

if units <= 100:
    bill = units * 5
else:
    if units <= 300:
        bill = 500 + (units - 100) * 8
    else:
        bill = 500 + 1600 + (units - 300) * 10

print(f"Bill: Rs {bill:.2f}")