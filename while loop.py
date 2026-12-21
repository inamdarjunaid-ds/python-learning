# #qs1 
# i = 1
# while i <= 100:
#     print(i)
#     i +=1

# #qs2
# i = 100
# while i >= 1:
#     print(i)
#     i -=1
    
# #qs3
# i = 1
# num = int(input("enter you number:"))
# while i <= 10:
#     print(num, "x", i, "=", num*i)
#     i +=1

# #qs4
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# idx = 0
# while idx <= len(nums)-1:
#     print(nums[idx])
#     idx +=1

#qs5 
nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x =36
i = 0 
while i < len(nums):
    if(nums[i] == x):
        print("FOUND at idx", i)
        break
    i +=1

