class Solution:
    def minimumEffortPath(self,heights: list[list[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        
        def can_reach(limit: int) -> bool:
            queue = deque([(0, 0)])
            visited = {(0, 0)}
            
            while queue:
                r, c = queue.popleft()
                if r == rows - 1 and c == cols - 1:
                    return True
                    
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                        if abs(heights[r][c] - heights[nr][nc]) <= limit:
                            visited.add((nr, nc))
                            queue.append((nr, nc))
            return False

        min_val = min(min(row) for row in heights)
        max_val = max(max(row) for row in heights)
        left, right = 0, max_val - min_val
        
        while left < right:
            mid = (left + right) // 2
            if can_reach(mid):
                right = mid
            else:
                left = mid + 1
                
        return left