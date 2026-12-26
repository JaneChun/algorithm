# O(log n) -> 이분탐색
# 이분탐색에는 정렬이 꼭 필요한게 아니라 중간값을 보고 절반을 버릴 수 있으면 사용 가능하다.
# mid와 mid+1을 비교해서 큰 쪽으로 범위를 좁힌다. 
# 배열 바깥이 마이너스 무한대라서 큰 쪽에는 반드시 피크가 있기 때문
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        while(left < right):
            mid = (left + right) // 2
            if nums[mid] < nums[mid + 1]: # mid + 1이 피크일 수 있으므로 mid + 1로 포인터 이동
                left = mid + 1
            else: # mid + 1 < mid 
                right = mid # 이 경우는 mid가 피크일 수 있으므로 mid로 포인터 이동
            
        return right
        