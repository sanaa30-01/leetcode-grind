class Solution(object):
    def reverseList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        #initalizing 2 pointers because we need to keep track of the previous and current nodes
        #require two pointers because we need to reverse the direction of the arrows and hence switch positions of null and head
        prev = None
        curr = head

        #iterating through the list
        while curr != None:

            #storing the next node in a temporary variable 
            temp = curr.next
            #reversing the direction of the arrows by pointing the current node to the previous node
            curr.next = prev
            #updating the previous node to the current node so that previous node shifts to the right
            prev = curr
            #updating the current node to the next node so that current node shifts to the right
            curr = temp

        #output prev because after iterating through the list, prev will be pointing to the new head of the reversed list
        return prev 