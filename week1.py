numbers = [3,6,8,10,12,1,18,20,22,25]
smallest = float("inf")  

for n in numbers:
    if n < smallest:
        smallest = n
        
print(smallest)


numbers = [3,6,8,10,12,1,18,20,22,25]
largest = float("-inf")  

for num in numbers:
    if num > largest:
        largest = num

print(largest)