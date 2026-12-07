class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        stack = []
        for n in nums:
            stack.append(-n)
        heapq.heapify(stack)

        while k:
            pop = heapq.heappop(stack)
            k-=1

        return -pop