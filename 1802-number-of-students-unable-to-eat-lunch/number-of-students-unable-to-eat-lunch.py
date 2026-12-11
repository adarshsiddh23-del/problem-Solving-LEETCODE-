from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q=deque(students)
        i=0
        attempts=0
        while q and attempts < len(q):
            if q[0] == sandwiches[i]:
                q.popleft()
                i+=1
                attempts=0
            else:
                students = q.popleft()
                q.append(students)
                attempts+=1
        return len(q)