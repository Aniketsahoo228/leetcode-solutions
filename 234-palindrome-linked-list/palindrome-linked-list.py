# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        self.front = head

        def check(current):
           
            if current is None:
               return True

            if not check(current.next):
                return False

            if self.front.val != current.val :
                return False

            self.front = self.front.next
            return True

        return check(head)                 