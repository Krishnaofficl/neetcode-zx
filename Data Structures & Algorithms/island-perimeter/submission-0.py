class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        perimeter = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]:
                    p = 4
                    if r>0 and grid[r-1][c]:
                        p -= 1
                    if r<len(grid)-1 and grid[r+1][c]:
                        p -= 1
                    if c>0 and grid[r][c-1]:
                        p -= 1
                    if c<len(grid[0])-1 and grid[r][c+1]:
                        p -= 1
                    perimeter += p
        return perimeter