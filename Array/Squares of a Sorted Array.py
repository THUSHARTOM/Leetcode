nums = [-7,-3,2,3,11]

class Solution:
    def sortedSquares(self, nums):
        sqrd = []
        for num in nums:
            sqrd.append(num*num)

        sqrd.sort()
        print(sqrd)


s = Solution()
s.sortedSquares(nums)