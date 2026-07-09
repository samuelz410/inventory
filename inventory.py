totals = {}
try:
    with open("transaction.txt", "r") as f:
        for line in f:
            name, amount = line.strip().split(",")
            totals[name] = totals.get(name, 0.0) + float(amount)
except FileNotFoundError:
    print("transaction.txt not found!")
print(" Combined Totals per Person:")
for name, total in totals.items():
    print(f"• {name}: {total:.2f} Birr")
low_balance = [name for name, total in totals.items() if total < 100]
print(f"\n Low Balance Alert (Under 100 Birr): {low_balance}")