class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)

        availableTasks = [-n for n in count.values()]
        heapq.heapify(availableTasks)

        coolDown = collections.deque()
        time = 0

        while availableTasks or coolDown:
            if availableTasks:
                cnt = heapq.heappop(availableTasks) + 1
                if cnt:
                    coolDown.append((cnt, time + n))
            else:
                time = coolDown[0][1]
            
            if coolDown and coolDown[0][1] == time:
                heapq.heappush(availableTasks, coolDown.popleft()[0])

            time += 1
        
        return time
            

        