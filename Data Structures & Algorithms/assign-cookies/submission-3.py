class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        n = 0
        j = 0

        for i in range(len(g)):
            p = j
            for k in range(p, len(s)):
                j += 1
                if s[k] >= g[i]:
                    print(s[k], g[i])
                    n += 1
                    break
            
            
        print(g)
        print(s)
        return n