class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ds1 = Counter(s1)
        n = len(s1)

        ds2 = Counter()
        l = 0
        for r in range(len(s2)):
            ds2[s2[r]] += 1
            if (r - l + 1) > n:
                ds2[s2[l]] -= 1
                if ds2[s2[l]] == 0:
                    del ds2[s2[l]]
                l += 1
            
            if ds2 == ds1:
                return True
        return False