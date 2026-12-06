class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        used = set()

        def backtrack(arr):
            if len(arr) == len(nums):
                result.append(arr[:])
                return

            for i in range(len(nums)):
                if i not in used:
                    arr.append(nums[i])
                    used.add(i)
                    backtrack(arr)
                    arr.pop()
                    used.remove(i)

        backtrack([])

        return result

# 시간복잡도 : O(N * N!) = N개로 만들 수 있는 순열 개수는 N! * 순열의 길이 N(slice 비용)
        