class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        longest=0
        for nums in s:
            if nums-1 not in s:
                length=1
                while nums+length in s:
                    length+=1
                longest=max(longest,length)
        return longest
            
        