from collections import OrderedDict

order = OrderedDict()
order["apple"] = 1
order["banana"] = 2 
order["orange"] = 3
order["grape"] = 4
print(order)

print(order["banana"])

for key, value in order.items():
    print(key, value)