# 오름차순 정렬 배열이 주어졌을 때 target이 나오는 첫 인덱스와 마지막 인덱스를 반환하라.
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # 첫 번째 인덱스 찾기
        left = 0
        right = len(nums) - 1
        first = -1

        while(left <= right):
            mid = (left + right) // 2
            if nums[mid] == target:
                first = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        # 마지막 인덱스 찾기
        left = 0
        right = len(nums) - 1
        last = -1

        while(left <= right):
            mid = (left + right) // 2
            if nums[mid] == target:
                last = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return [first, last]