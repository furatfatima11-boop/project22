tuple1 = (4,3,2,2,-1,18)
tuple2 = (2,4,8,8,3,2,9)
tuple3 = tuple1 + tuple2
print(tuple3)
product = 1
for num in tuple3:
    product = product * num
print("The product of all the numbers are:",product)