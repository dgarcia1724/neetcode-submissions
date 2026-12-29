# 853. Car Fleet

# 1. Problem:
# Given the positions and speeds of cars traveling toward a target,
# return the number of car fleets that arrive at the destination.
# Cars cannot pass each other. If a car catches up to another car,
# they become a fleet and travel at the same speed.


# 2. Example:
# Input: target = 10, position = [4,1,0,7], speed = [2,2,1,1]
# Output: 3
#
# Explanation:
# Cars at positions 4 and 7 meet at the destination.
# Cars at positions 1 and 0 cannot catch up to the fleets ahead.
# Therefore, we have 3 separate fleets.


# 3. Approach (Greedy):
# - Pair each car's position with its speed.
# - Sort by position in descending order so we process the cars
#   closest to the target first.
# - Calculate each car's arrival time assuming no cars block it.
# - If its arrival time is less than or equal to the fleet ahead,
#   it catches up and becomes part of that fleet.
# - Otherwise, it cannot catch up and forms a new fleet.
# - We only need to track the arrival time of the fleet immediately
#   ahead, so a stack is unnecessary.


# 4. Implementation:
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int: 
        # speed-distance-time triangle 
        # ----- d
        # --- s   t 

        # s = d /t
        # d = s * t
        # t = d / s

        # Process cars from closest to farthest from the target.
        # cars = sorted(zip(position, speed), reverse=True)


        cars = list(zip(position, speed))
        cars.sort(reverse=True)

        # cars = sorted( zip(position, speed), reverse = True) 
        # zip() creates an iterator in O(1).
        # sorted() consumes the iterator to generate N pairs in O(N).
        # Sorting those pairs takes O(N log N) in the worst case.
        # These costs are additive, not multiplicative.
        # Total Time: O(N + N log N) = O(N log N).

        fleets = 0
        
        
        prevTime = 0
        # Initialize to 0 to ensure the first car forms a new fleet,
        # since all arrival times are positive.

        for pos, spd in cars:
            # Calculate how long this car takes to reach the target.
            time = (target - pos) / spd

            # If this car takes longer than the fleet ahead,
            # it cannot catch up and must form a new fleet.
            if time > prevTime:
                fleets += 1
                prevTime = time

            # Otherwise, it joins the fleet ahead, whose arrival
            # time remains unchanged.

        return fleets


# 5. Time & Space Complexity:
#
# Time: O(N log N)
# - Pairing positions and speeds takes O(N).
# - Sorting the cars takes O(N log N).
# - Iterating through all cars takes O(N).
# - Sorting dominates, giving us O(N log N) overall.
#
# Space: O(N)
# - The sorted list stores N position-speed pairs.
# - The greedy traversal itself only uses O(1) additional space
#   because we track the previous fleet's arrival time instead
#   of maintaining a stack.