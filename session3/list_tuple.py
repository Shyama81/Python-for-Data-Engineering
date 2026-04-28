orders_list = [1, "2000-01-15", 200, "CLOSED"]
orders_tuple = (1,"2000-01-15", 200, "CLOSED",1)

# list is mutable and tuple is immutable
print(orders_list[3])
orders_list.append(100)
orders_list.insert(3, "OPENED")
print(orders_list)
print(orders_tuple)

print(orders_list.pop())
print(orders_list)

for x in orders_list:
    print(x)

range_start = int(input("Tell the first number:"))
range_end = int(input("Tell the last number"))
numbers = range(range_start, range_end +1)
sum = 0
for x in numbers:
    sum = sum + x
print(sum)


orders = [500, None, "INVALID", 500, 500.14 ]
sum = 0
for x in orders:
    if type(x)== int or type(x)==float:
        sum += x
    else:
        continue
print(x)   
# to find the index of the list
print(orders.index(500))
# to know if value of index is present or not
print(500 in orders) 
print(orders.count(500)) 
print(orders_tuple.count(1))

# order = [50, 100, 150, 200]
# new_order = order
# new_order[2] = 75
# print(order)  # this will add a new value in order as well because it is in same memory location

# to make change in new one but in old one then we have to use copy
order = [50, 100, 150, 200]
new_order = order.copy()
new_order[2] = 75
print(order)
print(new_order)

# find the list of unique customers
customers = [102, 103, 102, 104, 105, 106, 104, 105, 107]
unique_customer = []
for x in customers:
    if x in unique_customer:
        continue
    else:
        unique_customer.append(x)

print(unique_customer)
#   using a set instead of this for loop
unique_customers = set(customers)
print(unique_customers) 

################################################################3
# creating new list after applying transformation to the list
purchase_list = [100, 250, 350, 400, 650]
purchase_list_gst = []
for x in purchase_list:
    purchase_list_gst.append(x+x*0.18)
print(purchase_list_gst)    

# List comprehension
purchase_list1 = [100, 250, 350, 400, 650]
purchase_list_gst1 = [x+x*0.18 for x in purchase_list1]

purchase_list2 = [(100,5),(200,18),(300,10),(250,8)]
purchase_list_gst2 = []
for x in purchase_list2:
    purchase_list_gst2.append(x[0]+x[0]*x[1]/100)
print(purchase_list_gst2)    

purchase_list_gst3 = [x[0]+x[0]*x[1]/100 for x in purchase_list2]
print(purchase_list_gst3)

# nested loop
nested_loop = []
for i in range(1,5):
    nested_loop.append([i,i**2,i**3])
print(nested_loop)    

nested_loop1 = [[i,i**2,i**3] for i in range(1,5)]
print(nested_loop1)

flat_list = []
for sub_list in nested_loop:
    for item in sub_list:
        flat_list.append(item)
print(flat_list)

flat_list1 = [item for sub_list in nested_loop for item in sub_list]
print(flat_list1)

total_order_list = [[1,"2076-09-02",100,"CLOSED"],[2,"2087-03-06",101,"PENDING"],[3,"2063-02-01",102,"START"]]
final_order_list = [order for order in total_order_list if order[3] == "CLOSED"]
print(final_order_list)

# unpacking 
order_id, order_date, order_status = total_order_list