class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R,C = len(grid), len(grid[0])
        count = 0
        for r in range(R):
            for c in range(C):
                if grid[r][c]=="1":
                    count +=1
                    grid[r][c] = "0"
                    q = deque([(r,c)])
                    while q:
                        x,y = q.popleft()
                        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                            nx,ny = x+dx, y+dy
                            if (0<=nx<R and 0<=ny<C and grid[nx][ny]=="1"):
                                grid[nx][ny] = "0"
                                q.append((nx,ny))

        return count