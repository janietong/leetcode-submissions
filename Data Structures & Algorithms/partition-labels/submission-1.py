class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        d = defaultdict(list)

        for i, char in enumerate(s):
            d[char].append(i)

        # {x: [0, 3], y: [1, 4], z: [5, 7], b: [6, 9], i: [10, 10], s: [11, 11], l: [12, 12]}

        for char, vals in d.items():
            d[char] = [min(vals), max(vals)]

        stack = []
        for char, (start, end) in d.items():
            if not stack or stack[-1][2] < start:
                stack.append([[char], start, end])
            else:
                stack[-1][2] = max(end, stack[-1][2])
                stack[-1][0].append(char)

        # [[[x, y], 0, 4], [[z, b], 5, 9], [[i], 10, 10], [[s], 11, 11], [[l], 12, 12]]

        res = []
        for chars, start, end in stack:
            res.append(end - start + 1)
        return res