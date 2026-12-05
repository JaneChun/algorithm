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
        