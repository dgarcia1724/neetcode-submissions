class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Count each task's frequency: {task: frequency}.
        count = {}
        for task in tasks:
            count[task] = count.get(task, 0) + 1

        # Max heap: stores negative frequencies of available tasks.
        availableTasks = [-cnt for cnt in count.values()]
        heapq.heapify(availableTasks)

        time = 0

        # Queue: stores [-remainingFrequency, cooldownEndTime] pairs.
        coolDownQueue = deque()

        # Continue until all tasks are completed.
        while availableTasks or coolDownQueue:
            time += 1

            # If no tasks are available, jump to the earliest cooldown end time.
            if not availableTasks:
                time = coolDownQueue[0][1]

            else:
                # Greedily execute the task with the highest remaining frequency.
                # Add 1 because frequencies are negative.
                cnt = 1 + heapq.heappop(availableTasks)

                # If executions remain, put the task into cooldown.
                if cnt:
                    coolDownQueue.append([cnt, time + n])

            # Move the task back into the max heap once its cooldown ends.
            if coolDownQueue and coolDownQueue[0][1] == time:
                heapq.heappush(availableTasks, coolDownQueue.popleft()[0])

        return time


# Time & Space Complexity
#
# Time complexity: O(N log U) -> O(N)
# - O(N) to count task frequencies.
# - O(U) to construct and heapify the max heap.
# - O(N log U) to execute N tasks, each requiring at most
#   one heap pop and one heap push.
# - Queue operations take O(1).
# - Since U <= 26, O(N log 26) = O(N).
#
# Space complexity: O(U) -> O(1)
# - O(U) for the hashmap, max heap, and cooldown queue.
# - Since U <= 26, O(26) = O(1).
#
# Where:
# N = total number of tasks.
# U = number of distinct task types.
# n = required cooldown interval.


# Key Interview Talking Point
#
# I'm using a greedy approach to prioritize available tasks
# with the highest remaining frequency to minimize idle time.
#
# Max heap: Which available task should I execute next?
# Queue: When will a task finish its cooldown?
#
# A FIFO queue works because all tasks have the same cooldown duration.
# If no tasks are available, we skip directly to the earliest
# cooldown end time instead of simulating every idle interval.