class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        if 0 not in nums:
            return len(nums)-1
        
        left=0
        zeros=0
        maxLen=0

        for right in range(len(nums)):
            if nums[right]==0:
                zeros+=1

            while zeros>1:
                if nums[left]==0:
                    zeros-=1

                left+=1

            maxLen=max(maxLen,right-left)

        return maxLen