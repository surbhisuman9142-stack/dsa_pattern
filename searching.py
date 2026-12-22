nums = [10,20,30,40]
target = 30
for i in range(len(nums)):
    if nums[i] == target:
        print(i)
        break #linear search

nums = [10,20,30,40,50]
target = 40
left = 0
right = len(nums) - 1
while left <= right:
    mid = (left + right) // 2
    if nums[mid] == target:
        print(mid)
        break
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1 # binary search

# lower bound - first index jahan element target ke equal y greater ho
nums = [1,2,4,4,5]
target = 4
left = 0
right =   len(nums)
while left < right:
    mid = (left+right) // 2
    if nums[mid] < target:
        left = mid + 1
    else:
        right = mid
print(left)

#upper bound - first index jahan element target se  strictly greater ho
nums = [1,2,4,4,5]
target = 4
left = 0
right = len(nums)
while left < right:
    mid = (left+right) // 2
    if nums[mid] <= target:
        left = mid+1
    else:
        right = mid
print(left)