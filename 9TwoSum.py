def twoSum(num,key):
    for i in range(len(num)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == key:
                return [i,j]

num = [2,7,11,15]
key = 9

print(twoSum(num, key))