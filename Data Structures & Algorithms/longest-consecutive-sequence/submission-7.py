class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        res = 0
        store = set(nums)
        
        for num in nums:
            if (num-1) not in store:
                longest = 0
                while (num+longest) in store:
                    longest += 1
                    res = max(res, longest)

        return res