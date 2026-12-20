# 빈도 상위 k개 요소 반환

from collections import defaultdict, Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        sorted_count = sorted(count.items(), key=lambda x:x[1], reverse=True)

        return [x[0] for x in sorted_count[:k]]

# 시간복잡도 counter O(n) + sort O(n log n) = O(n log n)