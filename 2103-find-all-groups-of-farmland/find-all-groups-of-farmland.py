
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        ans = []

        rows = len(land)
        cols = len(land[0])

        for i in range(rows):
            for j in range(cols):

                if land[i][j] == 1:

                    # Check if this is top-left corner
                    if (i == 0 or land[i-1][j] == 0) and \
                       (j == 0 or land[i][j-1] == 0):

                        bottom = i
                        right = j

                        # Find bottom row
                        while bottom + 1 < rows and land[bottom+1][j] == 1:
                            bottom += 1

                        # Find right column
                        while right + 1 < cols and land[i][right+1] == 1:
                            right += 1

                        ans.append([i, j, bottom, right])

        return ans
