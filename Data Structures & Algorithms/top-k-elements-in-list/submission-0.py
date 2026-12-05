from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Counter return the frequency of list in dictionary: {element: frequency_int}
        counts = Counter(nums)

        # Create a bucket nested list where index = frequency (the commonalities of output)
        bucket = [[] for _ in range(len(nums) + 1)]
        for ele, freq in counts.items():
            bucket[freq].append(ele)

        # Iterate through the bucket list from the most frequent element(s) (backward)
        most = []
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                most.append(num)
                if len(most) >= k:
                    return most
