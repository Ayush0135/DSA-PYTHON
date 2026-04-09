my_tuple = ('apple','grapes','mango', 'grapes')
print(my_tuple)
#len(my_tuple)
#print(len(my_tuple))
#del my_tuple['apple'] 'tuple' object does not support item deletion
#print(my_tuple)

apple, grapes, mango, grapes = my_tuple
print(len(my_tuple))
my_tuple.append('candy')