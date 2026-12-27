###
# Calculates arithmetic mean of two integer numbers
#
def mean(x,y):
   srednia = (int(x) + int(y)) / 2
   return srednia

# takes two numbers from keyboard
n1 = input("Wprowadź pierwszą liczbę: ")
n2 = input("Wprowadź drugą liczbę: ")

# calculates arightmtic mean and print result
result = mean(n1,n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')