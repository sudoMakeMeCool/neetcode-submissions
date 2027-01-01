class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        position, speed = zip(*sorted(zip(position, speed)))
        # position, speed = list(position), list(speed)
        
        times = []
        for i in range(len(position)):
            times.append((target - position[i])/speed[i])
        
        last = times.pop()
        fleets = 1
        for _ in range(len(times)):
            if times[-1] > last:
                fleets += 1
            last = max(times.pop(), last)
            

        return fleets