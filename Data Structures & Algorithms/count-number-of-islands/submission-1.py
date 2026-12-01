class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def in_bounds(r, c):
            if r < 0 or r >= len(grid):
                return False
            elif(c < 0 or c >= len(grid[0])):
                return False
            else:
                return True
        if not grid:
            return 0
        
        n_rows, n_cols = len(grid), len(grid[0])
        visited = set()
        islands = 0

        def bfs(r, c):
            q = list()
            visited.add((r,c))
            q.append((r,c))
            while q:
                row,col = q.pop(0)
                directions = [(1, 0), (-1, 0), (0,1), (0,-1)]
                
                for dr, dc in directions:
                    new_r, new_c = row+dr, col+dc
                    if in_bounds(new_r, new_c) and grid[new_r][new_c] == '1' and (new_r, new_c) not in visited:
                        q.append((new_r, new_c))
                        visited.add((new_r, new_c))



        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == '1' and (r,c) not in visited:
                    bfs(r, c)
                    islands += 1
        return islands