lista = [{"country":"Denmark","gold":2,"silver":4,"bronze":6},
{"country":"Finland","gold":5,"silver":0,"bronze":4},
{"country":"USA","gold":12,"silver":5,"bronze":11},
{"country":"Peru","gold":0,"silver":1,"bronze":7}]

p = list(filter(lambda o: o["gold"]+o["silver"]+o["bronze"]>=10,lista))
for i in range(len(p)):
    print(f'{p[i]["country"]}: {p[i]["gold"]},{p[i]["silver"]},{p[i]["bronze"]}')