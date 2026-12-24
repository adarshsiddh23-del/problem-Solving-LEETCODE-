# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        low=head
        high=head
        while high and high.next:
            low=low.next
            high=high.next.next
        return low    



        