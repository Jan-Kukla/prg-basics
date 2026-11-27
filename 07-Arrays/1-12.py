categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]
najwiekszy_wydatek = max(expenses)
ktory_to = 0
for i in range(len(expenses)):
    if expenses[i] == najwiekszy_wydatek:
        ktory_to = i
print(categories[ktory_to])