class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRS = [[1,0],[0,1],[-1,0],[0,-1]]
        visit = set()
        islands = 0
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(r , c):
            stack = [(r,c)]
            while stack:
                row,col = stack.pop()
                for dx,dy in DIRS:
                    nr,nc = dx + row , dy + col
                    if 0 <= nr < ROWS and 0 <= nc <COLS and grid[nr][nc] == "1" and (nr,nc) not in visit:
                        visit.add((nr,nc))
                        stack.append((nr,nc))
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visit:
                    visit.add((r,c))
                    dfs(r,c)
                    islands += 1
            
        
        return islands