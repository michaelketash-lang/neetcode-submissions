class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        maxi = 0
        for num in nums:
            if num == 0:
                count = 0
            elif num == 1:
                count += 1
            
            maxi = max(maxi , count)
        return maxi