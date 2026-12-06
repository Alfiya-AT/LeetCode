class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t) or (len(s)==len(t) and s!=t):
            return False

        left=0
        for j in s:
            if j not in t[left:]:
                return False

            else:
                val=t[left]
                while j!=val:
                    left+=1
                    val=t[left]

                left+=1

        return True