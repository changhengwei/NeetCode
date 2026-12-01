class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Set remove duplicates
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False