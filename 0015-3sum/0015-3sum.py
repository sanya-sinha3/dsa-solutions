class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
         #sort
        nums.sort()                 
        result = []
        n = len(nums)

        for i in range(n):         
            #skip dupliacte of fixed number
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l = i + 1                
            r = n - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:        
                    l += 1
                elif total > 0:      
                    r -= 1
                else:                
                    result.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    # l ka duplicate skip
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return result