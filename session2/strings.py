# String concat
first_name = "Shyama"
second_name = "Mainali"
print(first_name+ ""+ second_name)

# indexing
name = "Shyama Mainali"
print(name[0])
print(name[-1])

# Slicing 
print(name[0:6])
print(name[6:len(name)])

#Printing last 5 characters
print(name[-5:])

#finding spaces and printing from spaces
index = name.find(" ")
print(name[index:])

#finding before spaces
print(name[0:index])

#To skip every 2 characters 
print(name[0:6:2])
print(name[-5:-1])

#Reverse a string
print(name[::-1])

# => find returns index of first occurance but if not found returns -1 (talking about characters)
# if we have a column name from a table  such as name, address, age,phone_number
order_df = "shyama , ktm, 20, +977 "
new_order_df = order_df.split(",")
print(new_order_df[2])