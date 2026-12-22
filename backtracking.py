#generate subsets
nums = [1,2]
result = []
def backtrack(index,path):
    if index == len(nums):
        result.append(path[:])
        return
    #include
    path.append(nums[index])
    backtrack(index + 1, path)
    # exclude
    path.pop()
    backtrack(index + 1,path)
backtrack(0,[])
print(result)

#permutation
nums = [1,2,3]
result = []
def backtrack(path, used):
    if len(path) == len(nums):
        result.append(path[:])
        return
    for i in range(len(nums)):
        if used[i]:
            continue
        used[i] = True
        path.append(nums[i])
        backtrack(path,used)
        path.pop()
        used[i] = False
backtrack([],[False] * len(nums))
print(len(result))