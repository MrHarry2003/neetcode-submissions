class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        low, high = 0, (m*n)-1

        while(low <= high):
            mid = low + (high-low)//2
            print(mid)
            row = mid//n
            col = mid%n

            mid_ele = matrix[row][col]
            if(mid_ele == target): return True
            elif(mid_ele > target): high = mid-1
            else: low = mid+1

        return False
