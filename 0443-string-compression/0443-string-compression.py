class Solution:
    def compress(self, chars: list[str]) -> int:
        
        n = len(chars)
        i = 0      # Read pointer for scanning consecutive groups
        index = 0  # Write pointer for in-place compression

        while i < n:
            curr_char = chars[i]
            count = 0

            while i < n and chars[i] == curr_char:
                i += 1
                count += 1

            chars[index] = curr_char
            index += 1

            if count > 1:
                for ch in str(count):
                    chars[index] = ch
                    index += 1

        return index