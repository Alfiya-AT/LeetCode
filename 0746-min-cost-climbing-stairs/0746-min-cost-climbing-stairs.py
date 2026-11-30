class Solution:
    
        
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        
        d={}
        def f(n,cost):
            if n<=1:
                return 0
            
            if n in d:
                return d.get(n)


            d[n]=min(cost[n-1]+f(n-1,cost), cost[n-2]+f(n-2,cost))
            return d.get(n)

        return f(len(cost),cost)