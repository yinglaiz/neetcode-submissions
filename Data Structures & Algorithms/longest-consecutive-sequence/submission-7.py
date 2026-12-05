class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        best = 0
        for i in nums:
            j = i
            count  = 1
            if i-1 in numset:
                continue
            while j + 1 in numset:
                count += 1
                j += 1
            best  = max(count, best)
        return best
