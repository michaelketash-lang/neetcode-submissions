class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freq = {}
        maxi , longest = float("-inf") , float("-inf")
        for right in range(len(s)):
            freq[s[right]] = freq.get(s[right] , 0) + 1
            maxi = max(maxi , freq[s[right]])

            while (right - left + 1) - maxi > k:
                freq[s[left]] -= 1
                left += 1
            
            longest = max(longest , right - left + 1)
        
        return longest