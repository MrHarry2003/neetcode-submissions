from heapq import heapify, heappop, heappush
from collections import deque, Counter

class Solution:
    # Optimized version of __intuitive_leastInterval funtion
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque()  # pairs of [-cnt, idleTime]
        while maxHeap or q:
            time += 1

            if not maxHeap:
                time = q[0][1]
            else:
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt:
                    q.append([cnt, time + n])
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time
    
    # Less optimized
    def __intuitive_leastInterval(self, tasks: List[str], n: int) -> int:
        # Negative frequencies turn Python's min-heap into a max-heap.
        # The task with the highest remaining frequency gets executed first.
        max_heap = [-freq for freq in Counter(tasks).values()]
        heapify(max_heap)

        # Stores (remaining_frequency, available_cycle).
        # A task cannot be executed again until its cooldown expires.
        cooldown = deque()

        cycles = 0

        while max_heap or cooldown:
            # Every iteration represents exactly one CPU cycle.
            cycles += 1

            if max_heap:
                # Execute the task with the highest remaining frequency.
                # Incrementing a negative frequency moves it closer to zero.
                freq = heappop(max_heap) + 1

                # Only tasks with remaining occurrences need to enter cooldown.
                if freq < 0:
                    # If executed at cycle C, the task becomes available at
                    # C + n + 1 (there must be n complete cycles in between).
                    cooldown.append((freq, cycles + n))

            # Cooldown entries are stored in execution order.
            # Since every task has the same cooldown n, their availability
            # cycles are also in increasing order.
            if cooldown and cooldown[0][1] == cycles:
                freq, _ = cooldown.popleft()

                # The task has completed its cooldown and can be scheduled again.
                heappush(max_heap, freq)

            # If max_heap is empty but cooldown isn't, the CPU must remain idle.
            # We still increment cycles until a task becomes available.

        # The loop ends only after every task has been executed.
        # No unnecessary trailing idle cycles are counted.
        return cycles