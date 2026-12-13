class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        q = deque()

        def add_cell(r,c):
            if (r<0 or r==ROWS or c<0 or c==COLS or (r,c) in visited or grid[r][c] == -1):
                return
            visited.add((r,c))
            q.append((r,c))

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    visited.add((i,j))
                    q.append((i,j))
        
        dist = 0
        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = dist

                add_cell(r+1,c)
                add_cell(r-1,c)
                add_cell(r,c-1)
                add_cell(r,c+1)
            dist += 1