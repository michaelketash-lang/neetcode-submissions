class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        sum1 = sum(nums)
        if sum1 % k != 0:
            return False
        nums.sort(reverse = True)
        target = sum1 // k
        visit = [False] * len(nums)

        def dfs(i , k , cur):
            if k == 0:
                return True
            
            if cur == target:
                return dfs(0 , k - 1 , 0)
            
            for j in range(i , len(nums)):
                if visit[j] or cur + nums[j] > target:
                    continue
                
                visit[j] = True
                if dfs(j + 1 , k , cur + nums[j]):
                    return True
                
                visit[j] = False

                if cur == 0 :
                    return False
            
            return False
        
        return dfs(0 , k ,0)


