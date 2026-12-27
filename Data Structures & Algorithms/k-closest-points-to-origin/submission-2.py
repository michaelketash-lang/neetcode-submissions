class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        for i in range(len(points)):
            x , y = points[i]

            distance = x ** 2 + y ** 2

            heapq.heappush(max_heap , (-distance , [x,y]))

            if len(max_heap) > k :
                heapq.heappop(max_heap)
        

        res = []
        while max_heap:
            dist , point = heapq.heappop(max_heap)

            res.append(point)
        

        return res

