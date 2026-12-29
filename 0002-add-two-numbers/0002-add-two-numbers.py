# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=None
        head=None
        carry=0
        while l1 or l2 or carry:
            if l1:
                a=l1.val
                l1=l1.next
            else:
                a=0
            if l2:
                b=l2.val
                l2=l2.next
            else:
                b=0
            total=a+b+carry
            carry=total//10
            digits=total%10
            new=ListNode(digits)
            if head==None:
                head=new
                curr=new
            else:
                curr.next=new
                curr=new
        return head