class Solution:
    def findMaxConsecutiveOnes(self, nums) -> int:
        start = []
        Max = 0
        consecutive = 0
        for i in range(len(nums)): 
            if nums[i] == 1: 
                start.append(1)
                print(start)
                if i == len(nums)-1:
                    Max = len(start)
                    if Max>consecutive:
                        consecutive = Max
                    start.clear()
            else:
                Max = len(start)
                if Max>consecutive:
                    consecutive = Max
                start.clear()
        print(consecutive)
        return consecutive
        
nums = [1,1,0,1,1,1]
S = Solution()
S.findMaxConsecutiveOnes(nums)