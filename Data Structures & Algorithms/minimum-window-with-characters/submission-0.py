class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        # Edge case : length of s < length of t
        have = 0
        hashMapT= Counter(t)
        hashMapS = {}
        l = 0
        need = len(hashMapT)
        res , resLen= [-1 , -1] , float("inf")
        # scan sliding window find a candidate and run from the end of it to the start

        for right in range(len(s)):
            ch = s[right]
            hashMapS[ch] = hashMapS.get(ch , 0) + 1

            if ch in hashMapT and hashMapS[ch] == hashMapT[ch]:
                have += 1
            
            while have == need:
                if (right - l + 1) < resLen:
                    res = [l , right]
                    resLen = right - l + 1
                
                hashMapS[s[l]] -= 1
                if s[l] in hashMapT and hashMapS[s[l]] < hashMapT[s[l]]:
                    have -= 1
                
                l += 1
            
        l,right = res

        return s[l : right + 1] if resLen != float("inf") else ""
        
            

        