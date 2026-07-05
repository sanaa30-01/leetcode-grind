class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        #find length of list
        length = 0
        curr = head

        while curr != None:
            length += 1
            curr = curr.next
        
        #find middle node by iterating through list but this time we iterate half the length of the list 
        toRet = head
        for i in range(length // 2):
            toRet = toRet.next
        
        #output toRet because after iterating through half the list, we end up at the middle node at the end
        return toRet 
