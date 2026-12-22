nums = [1,2,2,3,3,3]
freq = {}
for num in nums:
    freq[num] = freq.get(num,0) + 1
print(freq) # frequency count

nums  = [2,7,11,15]
target = 9
seen = {}
for i in range(len(nums)):
    difference = target - nums[i]
    if difference in seen:
        print([seen[difference],i])
        break
    seen[nums[i]] = i# two sum
s = "abcda"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch,0) + 1
for ch in s:
    if freq[ch] == 1:
        print(ch)
        break #first non-repeating character

a = [1,2,2,3]
b = [2,2,4]
result = list(set(a) & set(b))
print(result) # intersection of two array

nums = [1,2,3,1]
seen = set()
for num in nums:
    if num in seen:
        print(True)
        break
    seen.add(num)
else:
    print(False)# check duplicates
