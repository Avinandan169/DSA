# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def insertGreatestCommonDivisors(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        #Avinandan169
        def gcd(a,b):
            while b:
                a,b=b,a%b
            return a
        cur=head
        while cur and cur.next:
            nxt=cur.next
            cur.next=ListNode(gcd(cur.val,nxt.val),nxt)
            cur=nxt
        return head