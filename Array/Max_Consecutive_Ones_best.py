class Solution:
    def findMaxConsecutiveOnes(self, nums) -> int:
        temp = 0
        maxcount = 0

        for num in nums:
            if num == 1:
                temp+=1
            else:temp=0

            maxcount = max(temp, maxcount)
        print(maxcount)
        return maxcount
    
nums = [1,1,0,1,1,1]
S = Solution()
S.findMaxConsecutiveOnes(nums)