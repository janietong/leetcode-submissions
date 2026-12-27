class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for p, s in zip(position, speed):
            t = (target - p) / s
            cars.append((p, t))
        cars.sort(reverse=True)

        count = 0
        curTime = 0
        for p, t in cars:
            if t > curTime:
                count += 1
                curTime = t
        return count