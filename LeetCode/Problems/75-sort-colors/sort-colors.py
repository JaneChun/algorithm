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
            for _ in range(count[num]): # 6
                nums[idx] = num
                idx += 1
        
        return nums

        