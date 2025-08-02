arr = [0,4,1,0,0,8,0,0,3]

class Solution:
    def duplicateZeros(self, arr) -> None:
        zeroes = arr.count(0)
        n = len(arr)
        for i in range(n-1, -1, -1):
            if i + zeroes < n:
                arr[i + zeroes] = arr[i]
            if arr[i] == 0: 
                zeroes -= 1
                if i + zeroes < n:
                    arr[i + zeroes] = 0 



S = Solution()
S.duplicateZeros(arr)