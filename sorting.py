nums = [5,3,8,1]
n = len(nums)
for i in range(n):
    for j in range(0,n-i-1):
        if nums[j] > nums[j+1]:
            nums[j] , nums[j+1] = nums[j+1],nums[j]
print(nums) # bubble sort

nums = [5,3,8,1]
n = len(nums)
for i in range(n):
    minimum = i
    for j in range(i+1,n):
        if nums[j] < nums[minimum]:
            minimum = j
        nums[i],nums[minimum] = nums[minimum],nums[i]
print(nums)# selection sort

nums = [5,3,8,1]
for i in range(1,len(nums)):
    key = nums[i]
    j = i-1
    while j >= 0 and nums[j] > key:
        nums[j+1] = nums[j]
        j -= 1
    nums[j+1] = key
print(nums) # insertion sort

def merge_sort(nums):
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
print(merge_sort([5,3,8,1]))#merge sort

def quick_sort(nums):
    if len(nums) <= 1:
        return nums
    pivot = nums[-1]
    left = []
    right = []
    for num in nums[:-1]:
        if num <= pivot:
            left.append(num)
        else:
            right.append(num)
    return quick_sort(left) + [pivot] + quick_sort(right)
print(quick_sort([5,3,8,1]))# quick sort

nums = [4,2,2,1,3]
count = [0] * (max(nums)+1)
for num in nums:
    count[num] += 1
result = []
for i in range(len(count)):
    result.extend([i]*count[i])
print(result)# counting sort