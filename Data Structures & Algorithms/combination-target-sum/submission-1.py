class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(i , path , cur):
            if cur == target:
                res.append(path[:])
                return
            
            if i >= len(nums):
                return
            
            for j in range(i , len(nums)):
                if cur + nums[j] > target:
                    return
                
                path.append(nums[j])
                dfs(j , path , cur + nums[j])
                path.pop()
            
            

        

        dfs(0 , [] , 0)
        return res