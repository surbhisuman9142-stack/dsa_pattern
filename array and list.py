nums = [10,20,30,40]
for i in range(len(nums)):
    print(nums[i])#array traversal

nums = [5,2,9,1,7]
maximum = nums[0]
minimum = nums[0]
for num in nums:
    if num > maximum:
        maximum = num
    if num < minimum:
        minimum = num
print(maximum)
print(minimum)#maximum and minimum

nums = [1,2,3,4]
total = 0
for num in nums:
    total += num
print(total)#sum of array

nums = [1,2,3,4]
print(nums[::-1])#reverse an array

nums = [4,3,5,6]
left = 0
right = len(nums) - 1
while left < right:
    nums[left],nums[right] = nums[right],nums[left]
    left += 1
    right -= 1
print(nums)#reverse an array

nums = [10,20,5,30,20]
first = float('-inf')
second = float('-inf')
for num in nums:
    if num > first:
        second = first
        first = num
    elif num != first and num > second:
        second  = num
print(second)#second largest element

nums = [1,2,2,3,3,4]
result = []
for num in nums:
    if num not in result:
        result.append(num)
print(result)#remove duplicates

nums =  [1,2,3,4]
prefix = [0] * len(nums)
prefix[0] = nums[0]
for i in range(1,len(nums)):
    prefix[i] = prefix[i-1] + nums[i]
print(prefix)#prefix sum

nums = [-2,1,-3,4,-1,2,1,-5,4]
current = nums[0]
maximum = nums[0]
for num in nums[1:]:
    current = max(num,current+num)
    maximum = max(maximum,current)
print(maximum)
#kadane's algorithm maximum subarray