# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
food = 0
transport = 0
utilities = 0
tygodnie = [0,0,0,0]
razem = 0

for i in range(len(monthly_expenses)):
    food += monthly_expenses[i][0]
    transport += monthly_expenses[i][1]
    utilities += monthly_expenses[i][2]
    for j in range(3):
        tygodnie[i] += monthly_expenses[i][j]
        razem += monthly_expenses[i][j]

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',food)
print('Transport:',transport)
print('Utilities:',utilities)
print('Week 1:',tygodnie[0])
print('Week 2:',tygodnie[1])
print('Week 3:',tygodnie[2])
print('Week 4:',tygodnie[3])
print('---------------')
print('TOTAL:',razem)