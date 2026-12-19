class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = {}

        def dfs(i, j):
            if i == len(s) and j == len(p):
                return True
            
            if j == len(p):
                return False

            if (i, j) in dp:
                return dp[(i, j)]

            match = i < len(s) and (s[i] == p[j] or p[j] == ".")
            if j+1 < len(p) and p[j+1] == "*":
                match = dfs(i, j+2) or (match and dfs(i+1, j))
            else:
                match = match and dfs(i+1, j+1)
            dp[(i, j)] = match
            return match
        return dfs(0, 0)