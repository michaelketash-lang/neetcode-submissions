class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashMap = {0 : 1}
        res = 0
        prefix = 0

        for num in nums:
            prefix += num
            dif = prefix - k

            res += hashMap.get(dif , 0)
            hashMap[prefix] = 1 + hashMap.get(prefix , 0)
        
        return res