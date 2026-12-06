class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        index=0
        i=0
        n=len(nums)
        while i<n:
            if nums[i]!=0:
                nums[index]=nums[i]
                index+=1
            i+=1
        
        while index<n:
            nums[index]=0
            index+=1

        return nums