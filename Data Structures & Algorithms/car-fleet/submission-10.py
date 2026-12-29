class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int: 

        cars = list(zip(position, speed))
        cars.sort()

        fleet = 1
        # s = d/t 
        # t = d / s
        lastCarDistance = target - cars[-1][0] 
        lastCarSpeed = cars[-1][1]
        arrivalTime = lastCarDistance / lastCarSpeed

        for i in range(len(cars) - 2,-1,-1):
            currCar = cars[i]
            currCarTime = (target - currCar[0]) / currCar[1]

            # if time is less than prev, it caught up & do nothing

            if currCarTime > arrivalTime:
                fleet += 1
                arrivalTime = currCarTime
        
        return fleet

        