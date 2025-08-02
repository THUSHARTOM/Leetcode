nums = [3,2,2,3]
val = 3

class Solution:
    def removeElement(self, nums, val) -> int:
        for i in range(len(nums)):
            if nums[i] == val and i+1<len(nums):
                nums[i] = nums[i+1]

            print(nums)




S= Solution()
S.removeElement(nums, val)