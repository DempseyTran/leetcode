class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if target <= nums[0]:
            return 0
        elif target > nums[len(nums) - 1]:
            return len(nums)
        else:
            for i in range (1, len(nums)):
                if target <= nums[i] and target > nums[i-1] :
                    return i

        