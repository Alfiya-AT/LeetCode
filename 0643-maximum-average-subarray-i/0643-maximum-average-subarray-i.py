class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left=0
        right=k
        n=len(nums)
        curr=sum(nums[left:right])
        maxAvg=curr
        while right<n:
            curr=curr-nums[left]+nums[right]
            maxAvg=max(maxAvg,curr)
            right+=1
            left+=1
        return maxAvg/k