class Solution:
    def isAlienSorted(self, words: list[str], order: str) -> bool:
        idx = {c:i for i,c in enumerate(order)}
        
        def compare(s):
            return [idx[c] for c in s]
        
        return words == sorted(words, key = compare)
