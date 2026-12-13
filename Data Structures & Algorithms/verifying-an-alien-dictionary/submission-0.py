class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        idx = defaultdict(int)
        for i in range(len(order)):
            idx[order[i]] = i
        
        for i in range(len(words)-1):
            w1 = words[i]
            w2 = words[i+1]
            for j in range(len(w1)):
                if j==len(w2):
                    return False
                if w1[j]!=w2[j]:
                    if idx[w1[j]]>idx[w2[j]]:
                        return False
                    break
        return True