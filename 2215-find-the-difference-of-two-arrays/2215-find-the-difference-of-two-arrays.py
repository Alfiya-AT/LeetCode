class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ans=[0,0]
        d1=[]
        for i in nums1:
            if i not in nums2 and i not in d1:
                d1.append(i)

        d2=[]
        for j in nums2:
            if j not in nums1 and j not in d2:
                d2.append(j)


        ans[0]=d1
        ans[1]=d2

        return ans