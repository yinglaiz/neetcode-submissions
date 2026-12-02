class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Idea: put every number in a set so "is X here?" is O(1).
        # Then only count upward from the START of each run.
        # A number n is a start if n-1 is NOT in the set.
        # e.g. {2, 3, 4, 5, 10, 20}: starts are 2, 10 and 20.
        #      3, 4 and 5 are skipped, because they belong to 2's run.
        # Each run is counted exactly once, so the total work is O(n).
        numset = set(nums)
        longest = 0

        for n in numset:  # loop over the set, so duplicate starts aren't recounted
            if (n - 1) not in numset:
                # n is a start: walk n, n+1, n+2, ... until a number is missing.
                # length starts at 0, so the first check is n itself (always there).
                # e.g. n = 2: checks 2, 3, 4 and 5 (all in), then 6 (missing), so length = 4
                length = 0
                while (n + length) in numset:
                    length += 1
                longest = max(longest, length)

        return longest
                