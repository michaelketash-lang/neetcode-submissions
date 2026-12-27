class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashSet = set()
        longest = 0
        left = 0
        for right in range(len(s)):

            while s[right] in hashSet:
                hashSet.remove(s[left])
                left += 1
            
            hashSet.add(s[right])
            longest = max(longest , right - left + 1)
        
        return longest