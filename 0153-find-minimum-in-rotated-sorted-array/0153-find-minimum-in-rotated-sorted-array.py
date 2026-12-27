class Solution:
    def findMin(self, nums: list[int]) -> int:
        l, q = 0, len(nums) - 1
        while l < q:
            mid = (l + q) // 2
            if nums[mid] > nums[q]:
                l = mid + 1
            else:
                q = mid
        return nums[l]