stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
print(stack.pop())
print(stack)#stack-lifo

s = "({[]})"
stack = []
pairs = {
    ')':'(',
    '}':'{',
    ']':'['
}
for ch in s:
    if ch in "({[":
        stack.append(ch)
    else:
        if not stack or stack[-1]!= pairs[ch]:
            print(False)
            break
        stack.pop()
else:
    print(len(stack) == 0)#balanced parentheses


from collections import deque
queue = deque()
queue.append(10)
queue.append(20)
queue.append(30)
print(queue)
print(queue.popleft())
print(queue)#queue-fifo

nums = [2,1,3]
stack = []
result = [-1] * len(nums)
for i in range (len(nums)):
    while stack and nums[i] > nums[stack[-1]]:
        index = stack.pop()
        result[index] = nums[i]
    stack.append(i)
print(result)#monotonic stack