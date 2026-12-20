class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0, 0, 0]        
        for num in nums:
            count[num] += 1

        idx = 0
        for num in range(3): # 0, 1, 2
            for _ in range(count[num]):
                nums[idx] = num
                idx += 1
        
        return nums

        
        # 시간복잡도는 O(N), 공간복잡도 O(K), K가 크기 않을 때 쓰기 좋은 방법 (e.g. 나이, 점수, 알파벳 등)