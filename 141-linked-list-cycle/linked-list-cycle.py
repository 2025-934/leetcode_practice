# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        first=head
        last=head
        while last and last.next:
            first=first.next
            last=last.next.next
            if first==last:
                return True
        return False 

