class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        l = 0
        res = []
        for right,val in enumerate(nums):
            while q and nums[q[-1]] < val:
                q.pop()
            
            q.append(right)

            if l > q[0]:
                q.popleft()
            
            if (right + 1) >= k:
                res.append(nums[q[0]])
                l += 1
            
        return res
