class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        total = 0
        min_len = float('inf')

        for r in range(len(nums)):
            total += nums[r]              # window bada karo

            while total >= target:        # condition mil gayi
                min_len = min(min_len, r - l + 1)
                total -= nums[l]          # window chhoti karo
                l += 1

        return 0 if min_len == float('inf') else min_len