'''
expense = [200,49,298,5,50,10]
total = 0
larger = expense[0]
smallest = expense[0]
for money in expense:
   if money > larger:
    larger = money
   if money < smallest:
     smallest = money 
   total = total + money 
average = total / len(expense)
print(f"the total is : {total}")
print(f"the largest is : {larger}")
print(f"the smallest is : {smallest}")
print(f"the average is : {average}")
a = int(input("type a number :"))
b = int(input("type a number :"))

sum = a+b
print(sum)


#while loop star#
n=5
while n <= 50:
  print(n)
 
print("FINISHED")

'''
expenses= int(input("HOW MUCH DID YOU SPENT: "))
total=0
count=0
while expenses !=0:
    total=total+expenses
    count=count+1
    expenses=int(input("HOW MUCH IS YOUR EXPENSE: "))
if count>0:
    average=total/count
    print(f"average: {average}")
else:
    print("average: 0")
print(f"TOTAL expens and count : {total} {count} " )