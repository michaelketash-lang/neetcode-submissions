class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def helper():
            count = defaultdict(int)
            mini , maxi = min(nums) , max(nums)

            for val in nums:
                count[val] += 1
            

            i = 0

            for val in range(mini , maxi + 1):
                while count[val] > 0:
                    nums[i] = val
                    i += 1
                    count[val] -= 1
        
        helper()
        return nums