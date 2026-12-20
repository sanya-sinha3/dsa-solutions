class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l=0
        r=0
        n=len(nums)
        count=0
        maxlen=0
        while r<n:
            if nums[r]==0:
                count+=1
            while count>k:
                if nums[l]==0:
                    count-=1
                l+=1
            maxlen=max(maxlen,r-l+1)
            r+=1
        return maxlen
            
