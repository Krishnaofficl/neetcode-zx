class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        graph = [[] for _ in range(numCourses)]
        indeg = [0]*numCourses
        reach = [[False]*(numCourses) for _ in range(numCourses)]

        for u,v in prerequisites:
            graph[u].append(v)
            indeg[v] += 1
            reach[u][v] = True

        q = deque()

        for i in range(numCourses):
            if indeg[i]==0:
                q.append(i)

        while q:
            u = q.popleft()

            for v in graph[u]:

                indeg[v] -= 1

                for preq in range(numCourses):
                    if reach[preq][u]:
                        reach[preq][v] = True
                
                if indeg[v]==0:
                    q.append(v)

        ans = []

        for u,v in queries:
            ans.append(reach[u][v])

        return ans