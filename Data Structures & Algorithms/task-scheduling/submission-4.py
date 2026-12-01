class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # I'll use a greedy approach with a max heap and a queue.
        #
        # At each time interval, I'll prioritize the available task
        # with the highest remaining frequency.

        # Count the frequency of each task.
        # Structure: {task: frequency}
        count = Counter(tasks)

        # Max heap: stores the remaining frequencies of available tasks.
        # Structure: [-frequency, -frequency, ...]
        # Root: the task with the highest remaining frequency (negated).
        #
        # Negate the frequencies to simulate a max heap in Python.
        availableTasks = [-cnt for cnt in count.values()]
        heapq.heapify(availableTasks)

        # Track the total number of time intervals elapsed.
        time = 0

        # Queue: stores tasks that are currently in cooldown.
        # Structure: [[-remainingFrequency, cooldownEndTime], ...]
        # Front: the task whose cooldown ends the earliest.
        coolDownQueue = deque()

        # Continue until there are no available tasks
        # and no tasks remaining in cooldown.
        while availableTasks or coolDownQueue:
            time += 1

            # If no tasks are currently available, the CPU must idle.
            # Instead of incrementing time one interval at a time,
            # jump directly to the earliest cooldown end time.
            if not availableTasks:
                time = coolDownQueue[0][1]

            else:
                # Greedily execute the available task with
                # the highest remaining frequency.
                #
                # Since frequencies are negative, adding 1
                # decreases the actual remaining frequency by 1.
                # Example: -3 + 1 = -2 (3 remaining becomes 2).
                cnt = 1 + heapq.heappop(availableTasks)

                # If this task still has remaining executions,
                # place it into the cooldown queue.
                #
                # Its cooldown ends at time + n, meaning it
                # can be executed again at time + n + 1.
                if cnt:
                    coolDownQueue.append([cnt, time + n])

            # If the task at the front of the queue has finished
            # its cooldown, move it back into the max heap.
            #
            # It will become available for execution
            # during the next time interval.
            if coolDownQueue and coolDownQueue[0][1] == time:
                heapq.heappush(availableTasks, coolDownQueue.popleft()[0])

        # Return the total time required to execute all tasks,
        # including any necessary idle intervals.
        return time


# Time & Space Complexity
#
# Time complexity: O(N log U)
#
# - O(N) to count the frequency of each task.
# - O(U) to construct and heapify the max heap.
# - O(N log U) to execute all tasks.
#   - O(log U) to pop a task from the max heap.
#   - O(1) to append a task to the cooldown queue.
#   - O(1) to remove a task from the cooldown queue.
#   - O(log U) to push a task back into the max heap.
#
# Each task execution requires at most one heap pop
# and one heap push.
#
# We also skip unnecessary idle iterations by jumping directly
# to the earliest cooldown end time.
#
# Since there are at most 26 distinct task types:
#
# O(N log 26) = O(N).
#
#
# Space complexity: O(U)
#
# - O(U) for the frequency hashmap.
# - O(U) for the max heap.
# - O(U) for the cooldown queue.
#
# Each distinct task type is represented in either the max heap
# or the cooldown queue while it has remaining executions.
#
# Since there are at most 26 distinct task types:
#
# O(26) = O(1) extra space.
#
# Where:
# N = total number of tasks.
# U = number of distinct task types.
# n = required cooldown interval.


# Key Interview Talking Point
#
# I'm using two data structures to efficiently answer
# two different questions:
#
# Max heap: Which available task should I execute next?
# Queue: When will a task finish its cooldown?
#
# The greedy approach prioritizes tasks with the highest
# remaining frequency because these tasks require the most
# cooldown intervals between their executions.
#
# Executing them early allows us to fill their cooldown
# intervals with other tasks, minimizing unnecessary idle time.
#
# I'm using a FIFO queue because every task has the same
# cooldown duration. Therefore, tasks enter the queue in
# the same order that their cooldowns will end.
#
# Finally, when no tasks are available, I jump directly
# to the earliest cooldown end time rather than simulating
# every idle interval individually.