nums = [555,901,482,1771]

class Solution:
    def findNumbers(self, nums) -> int:
        count = 0
        for num in nums:
            if len(str(abs(num)))%2 == 0:
                count+=1

        print(count)

s = Solution()
s.findNumbers(nums)