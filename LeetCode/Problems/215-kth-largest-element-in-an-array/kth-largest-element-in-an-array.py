# 정렬했을 때 k번째로 큰 요소 찾기

import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # 최소 힙은 최소값이 루트에 온다. 
        # 힙 길이를 k로 유지하면, 힙에는 가장 큰 숫자 k개만 남으므로
        # 루트가 k번째로 큰 요소가 된다.
        heap = []

        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            else:
                heapq.heappush(heap, num)
                heapq.heappop(heap)

        return heap[0]


    # 시간복잡도: O(n log k), 공간복잡도: k (힙 길이)
    # 힙 푸시: log(k) * n번 반복