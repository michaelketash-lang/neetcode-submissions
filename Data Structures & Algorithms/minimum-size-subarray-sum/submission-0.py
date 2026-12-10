class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left= 0
        sum1 = 0
        shortest = float("inf")
        for right in range(len(nums)):
            sum1 += nums[right]
            while sum1 >= target:
                shortest = min(shortest , right - left + 1)
                sum1 -= nums[left]
                left += 1
            
        
        return shortest if shortest != float("inf") else 0