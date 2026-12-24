# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        def count(head):
            c=0
            temp=head
            while temp:
                c+=1
                temp=temp.next
            return c
        n=count(head)
        mid=n//2
        temp=head
        for i in range(mid):
            temp=temp.next
        return temp
    

  
        