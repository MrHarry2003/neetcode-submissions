class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if(not len(position)): return 0
        speed_map = {pos: spd for pos, spd in zip(position, speed)}
        # Single lane road so the front most cars will decide the number of fleets
        sorted_positions = sorted(position)
        time_to_reach_stack = []

        # time = (target - position) / speed. Two cars will form a fleet if and only if
        # the car ahead has a time that is greater than or equal to the time of the car. 
        for pos in sorted_positions:
            time_required = (target-pos)/speed_map[pos]
            time_to_reach_stack.append(time_required)
        
        no_of_fleet, last_time_required = 1, time_to_reach_stack.pop()
        while(len(time_to_reach_stack)):
            while(time_to_reach_stack and last_time_required >= time_to_reach_stack[-1]):
                time_to_reach_stack.pop()
            
            if(len(time_to_reach_stack)):
                no_of_fleet += 1
                last_time_required = time_to_reach_stack.pop()
            
        return no_of_fleet
