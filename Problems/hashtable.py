class Solution(object):
    def twoSum(self, nums, target):
        ansr = []
        hashtable = {}
        print(nums)
        #First create a hash table
        for i,num in enumerate(nums):
            print(i, hashtable)
            check = target - num
            print("Check = ",check)
            if check in hashtable:
                # as there is exactly one solution
                return hashtable[check], i
            hashtable[num] = i

        return
        


a = Solution()
print(a.twoSum([2,3,2], 5))