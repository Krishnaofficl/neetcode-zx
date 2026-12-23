class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(numCourses)]
        indeg = [0]*(numCourses)

        for v,u in prerequisites:
            graph[u].append(v)
            indeg[v]+=1

        q = deque()

        for i in range(numCourses):
            if indeg[i]==0:
                q.append(i)
        
        visited = []
        count = 0

        while q:
            u = q.popleft()
            count+=1
            visited.append(u)

            for v in graph[u]:
                indeg[v]-=1
                if indeg[v]==0:
                    q.append(v)
        
        return visited if count==numCourses else []