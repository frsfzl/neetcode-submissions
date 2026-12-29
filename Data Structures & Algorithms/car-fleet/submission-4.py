class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        cars = sorted(zip(position, speed), reverse=True)
        current = 0

        for p, s in cars:
            time = (target - p) / s
            if time > current:
                fleets += 1
                current = time
        
        return fleets
