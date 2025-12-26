from collections import deque

def algorithm2(grid, k=1):
    rows, cols = len(grid), len(grid[0])
    queue = deque([(0, 0, k, 0)])
    visited = set([(0, 0, k)])
    
    while queue:
        r, c, rem_k, steps = queue.popleft()
        
        if r == rows - 1 and c == cols - 1:
            return steps
        
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                new_k = rem_k - grid[nr][nc]
                
                if new_k >= 0 and (nr, nc, new_k) not in visited:
                    visited.add((nr, nc, new_k))
                    queue.append((nr, nc, new_k, steps + 1))
    return -1