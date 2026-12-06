class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        count=0
        n=len(s)
        vowels="AEIOUaeiou"
        for right in range(k):
            if s[right] in vowels:
                count+=1

        maxVal=count

        for right in range(k,len(s)):
            left=right-k
            if s[left] in vowels:
                count-=1
            if s[right] in vowels:
                count+=1
            if count>maxVal:
                maxVal=count
        return maxVal
