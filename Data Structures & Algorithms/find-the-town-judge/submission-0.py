class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        trusts = [0]*(n+1)
        for p,t in trust:
            trusts[t] += 1
            trusts[p] -=1
        for i in range(1,n+1):
            if trusts[i] == n-1:
                return i
        return -1