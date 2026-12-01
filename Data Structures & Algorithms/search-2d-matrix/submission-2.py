class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r = len(matrix)-1

        while l <=r:
            m = l + ((r - l)// 2)

            if matrix[m][0] <= target and matrix[m][-1] >= target:
                temp = matrix[m]
                low = 0
                high = len(temp)-1
                
                while low <= high:
                    mid = low + ((high-low)//2)

                    if temp[mid] == target:
                        return True
                    elif temp[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
                return False

            elif matrix[m][-1] < target:
                l = m + 1

            else:
                r = m - 1
        return False

                