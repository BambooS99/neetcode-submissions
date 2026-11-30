class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        res = set()
        for i in matrix:
            for j in i:
                res.add(j)
        if target in res:
            return True
        else:
            return False
            