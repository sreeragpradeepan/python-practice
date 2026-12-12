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

'''

def largest_of(expense):
    if len(expense)==0:
        return None
    larger=expense[0]
    for item in expense:
      if item>larger:
         larger=item
    return larger
#print(f"LARGER IS :{largest_of([])} ")


def smallest_of(expenses):
    if len(expenses)==0:
        return None
    smallest=expenses[0]
    for item in expenses:
        if item<smallest:
            smallest=item
    return smallest
#print(f"The smallest is : {smallest_of([123,45,6,88,0,7])}")



def average_of(expenses):
    if len(expenses)==0:
        return None
    count=0
    total=0
    for item in expenses:
        count=count+1
        total=total+item
    average=total/count
    return average
#print(f"The average is: {average_of([-30,-20,50]):.2f}")

def total_of(expenses):
    total = 0
    for item in expenses:
        total=total+item
    return total
    
    


expense = []
a = int(input("expenses : "))
while a !=0:
    expense.append(a)
    a = int(input("Expense : "))

if len(expense)==0:
    print("No expense")
else:
    print(f"THE TOTAL IS : {Total_of(expense)}")
    print(f"THE AVERAGE IS : {average_of(expense):.2f}")
    print(f"THE LARGEST IS : {largest_of(expense)}")
    print(f"THE SMALLEST IS : {smallest_of(expense)}")

