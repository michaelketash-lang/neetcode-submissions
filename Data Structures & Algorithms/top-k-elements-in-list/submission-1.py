class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we want to count the frequencies that will take O(N)

        # then i want to scan from right to left
        # add them into the res list until we reach length of k
        res = []
        count = [[] for i in range(len(nums) + 1)]
        hashMap = {}
        for num in nums:
            hashMap[num] = hashMap.get(num , 0) + 1
        
        for num,freq in hashMap.items():
            count[freq].append(num)
        
        for i in range(len(nums) , -1 , -1):
            for num in count[i]:
                if len(res) < k:
                    res.append(num)
                
                elif len(res) == k:
                    return res
        
        return res


