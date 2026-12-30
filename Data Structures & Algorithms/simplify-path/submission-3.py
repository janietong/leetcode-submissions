class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = path.split("/")
        res = []

        i = 0
        while i < len(parts):
            if parts[i] == "" or parts[i] == ".":
                i += 1
                continue
            
            if parts[i] == "..":
                if res:
                    res.pop()
            else:
                res.append(parts[i])
            i += 1
        return "/" + "/".join(res)
            