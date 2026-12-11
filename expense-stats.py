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