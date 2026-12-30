class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num = 0
        cur = []
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                stack.append((num, cur))
                num = 0
                cur = []
            elif ch == "]":
                count, prev = stack.pop()
                prev.append(count * "".join(cur))
                cur = prev
            else:
                cur.append(ch)
        return "".join(cur)