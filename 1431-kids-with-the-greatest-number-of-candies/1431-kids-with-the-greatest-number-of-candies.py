class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        gratest=max(candies)
        res=[]

        for i in candies:
            if i+extraCandies>=gratest:
                res.append(True)

            else:
                res.append(False)
                
        return res