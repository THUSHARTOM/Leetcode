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

    def duplicateZerosSimple(self, arr) -> None:
        tranformed_arr = []
        for num in arr:
            if num == 0:
                tranformed_arr.append(0)
            tranformed_arr.append(num)
        
        for i in range(len(arr)):
            arr[i] = tranformed_arr[i]
        return arr
    
    def duplicateZerosOptimized(self, arr) -> None:
        # use two pointers to avoid extra space
        # Copy elements from right to left

        # count the number of zeroes 
        zeroes = arr.count(0)
        print(f"Number of zeroes: {zeroes}")

        # pointers
        i = len(arr) - 1
        j = len(arr) + zeroes - 1

        while i >= 0:
            
            if arr[i] != 0:
                if j < len(arr): arr[j] = arr[i]
            else:
                if j < len(arr): arr[j] = 0
                j -= 1
                if j < len(arr): arr[j] = 0                    
                    
            i -= 1
            j -= 1
        return arr


S = Solution()
# S.duplicateZeros(arr)
print(S.duplicateZerosOptimized(arr))