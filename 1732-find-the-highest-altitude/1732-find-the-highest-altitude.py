class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        maxVal=0
        curr=0

        for i in range(len(gain)):
            curr+=gain[i]
            maxVal=max(maxVal,curr)

        return maxVal