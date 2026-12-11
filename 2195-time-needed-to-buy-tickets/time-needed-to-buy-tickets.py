from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        q = deque(tickets)
        time = 0
        while q[k] > 0:
            for i in range(len(q)):
                if q[i] > 0:
                    q[i] -= 1
                    time += 1

                    if q[k] == 0:
                        return time