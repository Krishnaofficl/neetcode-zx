class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        graph = [[] for _ in range(numCourses)]
        indeg = [0]*(numCourses)

        for course,preq in prerequisites:
            graph[preq].append(course)
            indeg[course]+=1

        q = deque()

        for i in range(numCourses):
            if indeg[i]==0:
                q.append(i)
        
        visited_count = 0

        while q:
            u = q.popleft()
            visited_count+=1

            for v in graph[u]:

                indeg[v]-=1

                if indeg[v]==0:
                    q.append(v)

        return visited_count==numCourses