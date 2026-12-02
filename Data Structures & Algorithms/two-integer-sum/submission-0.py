class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i

        
# Self attempt: O(n2) in time
# Bug fix: enumerate() replace index() to tolerate duplicates
#          use start= in enumerate to avoid difference in index of enumerate() list and original list
#       
# for index_i, i in enumerate(nums):
#     for index_j, j in enumerate(nums[index_i + 1:], start=index_i + 1):
#             if i + j == target:
#                 return [index_i, index_j]
