class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        row = len(matrix)
        col = len(matrix[0])

        l = 0
        r = row*col-1

        while l <= r :

            mid = l + (r-l)//2

            x = mid // col
            y = mid % col

            val = matrix[x][y]

            if val < target :
                l = mid+1
            elif val > target :
                r = mid-1
            else :
                return True

        return False