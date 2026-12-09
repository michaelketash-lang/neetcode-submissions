class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        longest = 0
        bank = set(s)
        for c in bank:
            left = 0
            count = 0
            for right in range(len(s)):
                if c != s[right]:
                    count += 1

                while count > k:
                    if s[left] != c:
                        count -= 1
                    
                    left += 1
            
                longest = max(longest , right - left + 1)
        return longest

            

            