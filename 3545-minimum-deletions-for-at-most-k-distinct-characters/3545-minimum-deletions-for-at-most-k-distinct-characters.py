class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        for ch in s:
            d[ch] = d.get(ch, 0) + 1

        if len(d) <= k:
            return 0

        freqs = sorted(d.values())
        return sum(freqs[: len(d) - k])