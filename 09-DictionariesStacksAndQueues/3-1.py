import queue

# creates a stack
cards = queue.LifoQueue()

# adds elements to the top of the stack
cards.put(2)
cards.put(3)
cards.put(7)
cards.put(4)
cards.put(1)
cards.put(9)
cards.put(8)

card = cards.get()
suma = card
card = cards.get()
suma += card
print(suma)

suma = 0
while not cards.empty():
    card = cards.get()
    suma += card
print(suma)