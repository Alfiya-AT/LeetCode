class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        n=len(nums)
        left=0
        right=n-1
        nums.sort()
        count=0
        while left<right:
            if nums[left]+nums[right]==k:
                count+=1
                left+=1
                right-=1
            elif nums[left]+nums[right]>k:
                right-=1
            else:
                left+=1


        return count