import math
big_data_course = 800
auzure_course = 600
big_data_enrollment = 50
auzure_enrollment = 100

total_revenue = (big_data_course * big_data_enrollment + auzure_course * auzure_enrollment)
print(f"total revenue is : {total_revenue}")

avg_order_price = (big_data_course * big_data_enrollment + auzure_course * auzure_enrollment)/(big_data_enrollment + auzure_enrollment)
print(f"total average order price is: {avg_order_price}")

total_value = 2008.68
print(math.ceil(total_value))
print(math.floor(total_value))
print(math.fabs(total_value))