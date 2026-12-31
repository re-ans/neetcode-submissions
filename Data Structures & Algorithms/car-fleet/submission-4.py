class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed = sorted(zip(position, speed), reverse=True)
        stack = []
        # fleets = 0

        for pos, spe in pos_speed:
            time = (target - pos) / spe
            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)
        
