# 1929. Concatenation of Array
# logic: use list concatenation to return the concatenated array
class Solution:
    def getConcatenation(self, nums):
        return nums+nums
    
# Shuffle the Array
# logic: use list comprehension to create the shuffled array
class Solution:
    def shuffle(self, nums, n):
        return [nums[i//2 + n*(i%2)] for i in range(2*n)]
    
# Max Consecutive Ones III
# logic: use sliding window technique to find the maximum length of subarray with at most k zeros
class Solution:
    def longestOnes(self, nums, k):
        left = 0
        max_length = 0
        zero_count = 0
        
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            
            max_length = max(max_length, right - left + 1)
        
        return max_length
    
# Max Consecutive Ones II
# logic: use sliding window technique to find the maximum length of subarray with at most one
class Solution:
    def findMaxConsecutiveOnes(self, nums):
        left = 0
        max_length = 0
        zero_count = 0
        
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            
            while zero_count > 1:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            
            max_length = max(max_length, right - left + 1)
        
        return max_length

# Set Missmatch
# logic: use set to find the missing and repeating number
class Solution:
    def findErrorNums(self, nums):
        n = len(nums)
        num_set = set()
        duplicate = -1
        
        for num in nums:
            if num in num_set:
                duplicate = num
            else:
                num_set.add(num)
        
        missing = sum(range(1, n + 1)) - sum(num_set)
        
        return [duplicate, missing]

# Second approach
class Solution:
    def findErrorNums(self, nums):
        actualsum = sum(nums)
        duplicate = sum(set(nums))
        n = len(nums)
        expectedsum = n * (n + 1) // 2
        missing = expectedsum + duplicate - actualsum
        return [duplicate, missing]
    
# How many numbers are smaller than the current number
# logic: use dictionary to store the count of each number and then use it to find the count of smaller numbers
class Solution:
    def smallerNumbersThanCurrent(self, nums):
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        result = []
        for num in nums:
            smaller_count = sum(v for k, v in count.items() if k < num)
            result.append(smaller_count)
        
        return result