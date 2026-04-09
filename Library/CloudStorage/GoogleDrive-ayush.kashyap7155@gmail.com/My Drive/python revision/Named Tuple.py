from collections import namedtuple

person = namedtuple("person", "name age city")
p1 = person("ayush", 20, "delhi")
p2 = person("john", 30, "new york")
p3 = person("alice", 25, "london")

print(p1,p2,p3)

