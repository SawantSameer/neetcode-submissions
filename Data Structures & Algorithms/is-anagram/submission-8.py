class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False            
        maps = {}
        for c in s:
            maps[c] = 1+maps.get(c, 0)

        for c in t:
            if c not in maps:
                return False
            maps[c]-=1
            if maps[c]<0:
                return False

        return True