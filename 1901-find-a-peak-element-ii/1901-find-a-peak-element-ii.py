class Solution(object):
    def findPeakGrid(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        m = len(mat)
        n = len(mat[0])
        left, right = 0, n - 1

        while left <= right:
            mid = left + (right - left) // 2

            max_row = 0
            for r in range(1, m):
                if mat[r][mid] > mat[max_row][mid]:
                    max_row = r

            curr_val = mat[max_row][mid]
            left_val = mat[max_row][mid - 1] if mid > 0 else -1
            right_val = mat[max_row][mid + 1] if mid + 1 < n else -1

            if left_val > curr_val:
                right = mid - 1
            elif right_val > curr_val:
                left = mid + 1
            else:
                return [max_row, mid]

        return [-1, -1]