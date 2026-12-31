class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxSoFar = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                maxSoFar = max(maxSoFar, (i - idx) * height)
                start = idx
            stack.append((start, h))
        
        for i, h in stack:
            maxSoFar = max(maxSoFar, (len(heights) - i) * h)
        return maxSoFar