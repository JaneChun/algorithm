class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []

        def backtrack(arr, startIdx):
            result.append(arr[:])
            
            for i in range(startIdx, len(nums)):
                arr.append(nums[i])
                backtrack(arr, i + 1)
                arr.pop()
            

        backtrack([], 0)
        
        return result

# 시간복잡도: O(2^N * N) 각 요소마다 선택지가 2(넣는다, 안넣는다) * slice 비용