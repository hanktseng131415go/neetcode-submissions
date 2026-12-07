class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = []
        for x, y in points:
            distance.append(((x**2 + y**2)**0.5, (x, y)))
        
        heapq.heapify(distance)

        out = []
        while k:
            out.append(heapq.heappop(distance)[1])
            k -=1
        
        return out
