class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        res = 0

        stack = []
        visited = set()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    stack.append((r,c))
                    visited.add((r,c))
                    break
                    
            if stack:
                break
        
        while stack:
            r,c = stack.pop()

            for x,y in directions:
                nr,nc = r+x,c+y

                if 0<=nr<rows and 0<=nc<cols and grid[nr][nc]==1:
                    if (nr,nc) not in visited:
                        stack.append((nr,nc))
                        visited.add((nr,nc))
                else:
                    res +=1
        
        return res