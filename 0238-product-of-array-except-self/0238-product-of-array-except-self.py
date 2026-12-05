class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        left=[1 for _ in range(n)]
        right=[1 for _ in range(n)]

        val=1

        for i in range(1,n):
            val*=nums[i-1]
            left[i]=val

        val2=1
        for j in range(n-2,-1,-1):
            val2*=nums[j+1]
            right[j]=val2

        return [left[i]*right[i] for i in range(n)]