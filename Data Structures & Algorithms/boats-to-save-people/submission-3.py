class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        l = 0
        r = len(people) - 1
        boats = 0

        while l <= r:
            cur = people[l] + people[r]
            if cur <= limit:
                boats += 1
                r -= 1
                l += 1
            else:
                boats += 1
                r -= 1
        return boats