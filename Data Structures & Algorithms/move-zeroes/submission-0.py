class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        result = [0] * n
        insert_pos = 0

        # Collect non-zero elements
        for num in nums:
            if num != 0:
                result[insert_pos] = num
                insert_pos += 1

        # Copy result back into nums
        for i in range(n):
            nums[i] = result[i]