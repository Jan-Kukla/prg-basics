import queue
kolejka = queue.Queue()
kolejka.put(3)
kolejka.put(33)
kolejka.put(333)
pierwszy = kolejka.get()
drugi = kolejka.get()
trzeci = kolejka.get()
print(pierwszy," ",drugi," ",trzeci)