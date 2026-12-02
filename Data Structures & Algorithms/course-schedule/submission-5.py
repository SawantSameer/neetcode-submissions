class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0]*numCourses
        adj = [[] for _ in range(numCourses)]

        for x,y in prerequisites:
            indegree[y] +=1
            adj[x].append(y)

        q = deque()
        for i in range(numCourses):
            if not indegree[i]:
                q.append(i)

        if not q:
            return False

        cnt = 0
        while q:
            node = q.popleft()
            cnt+=1
            for nei in adj[node]:
                indegree[nei]-=1
                if not indegree[nei]:
                    q.append(nei)

        return cnt==numCourses