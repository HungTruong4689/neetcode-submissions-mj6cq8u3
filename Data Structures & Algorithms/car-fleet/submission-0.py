class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        s = set()
        change = [0]*len(position)
        for c in range(len(position)):
            change[c]= math.ceil((target - position[c])/speed[c])

        for i in change:
            s.add(i)
        return len(s)