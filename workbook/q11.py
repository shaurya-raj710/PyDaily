# Read units used u. 
# The rate is Rs 3 per unit for the first 100 units, Rs 5 per unit for the next 100, 
# and Rs 8 per unit for anything above 200. 
# Print the bill.

u = int(input())
bill =0
if u<=100:
    bill = bill + u*3

elif u>100 and u<=200:
    sec = u-100
    first = u-sec
    bill = (sec*5)+(first*3)

elif u>200:
    third = u-200
    bill = (100*3)+(100*5)+(third*8) 
print(bill)
