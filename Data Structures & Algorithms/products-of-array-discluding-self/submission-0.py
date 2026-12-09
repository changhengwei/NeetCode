class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Though, output = [1] * n, preallocating the memory block is negligible faster
        output = []
        n = len(nums)
        
        # Calculate prefix products (product of all the elements to the left)
        prefix = 1
        for i in range(n):
            # Append before multiply, since the first value should be 1, since there is no num b4
            # The last value will be the products of all except the last num in nums
            output.append(prefix) 
            prefix *= nums[i]

        # Calculate suffix products (product of all the elements to the right)
        suffix = 1 
        for i in range (n - 1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output
        