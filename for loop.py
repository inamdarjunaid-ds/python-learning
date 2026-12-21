#qs1 
nums = [1, 2, 3, 4, 5]

for val in nums:
    print(val)

#qs2
tup = (1, 2, 3, 4, 5, 6, 7, 8, 9)

for nums in tup:
    print(nums)

#qs3
str = "python learning"

for char in str:
    if(char == "g"):
        print("g FOUND")
        break 
    print(char)

else:
    print("END")

#qs4
list =[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for nums in list:
    print(nums)

#qs5
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x = 81
idx = 0
for val in nums:
    if(val == x):
        print("FOUND at idx", idx)
    idx += 1 