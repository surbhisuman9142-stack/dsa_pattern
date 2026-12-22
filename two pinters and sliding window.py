nums = [1,2,3,4,6]
target = 6
left = 0
right = len(nums) - 1
while left < right:
    total = nums[left] + nums[right]
    if total == target:
        print(left,right)
        break
    elif total < target:
        left += 1
    else:
        right -= 1#two pointers

nums = [2,1,5,1,3,2]
k = 3
window_sum = sum(nums[:k])
maximum = window_sum
for i in range(k,len(nums)):
    window_sum += nums[i]
    window_sum -= nums[i-k]
    maximum = max(maximum,window_sum)
print(maximum)#sliding window - fixed size

nums = [2,3,1,2,4,3]
target = 7
left = 0
total = 0
answer = float('inf')
for right in range(len(nums)):
    total += nums[right]
    while total >= target:
        answer = min(answer,right-left+1)
        total -= nums[left]
        left += 1
print(answer)#sliding window - variable size
