class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists):
        if not lists:
            return None
        return self.mergeRange(lists, 0, len(lists) - 1)
    
    def mergeRange(self, lists, left, right):
        if left == right:
            return lists[left]
        mid = (left + right) // 2
        return self.mergeTwoLists(
            self.mergeRange(lists, left, mid),
            self.mergeRange(lists, mid + 1, right)
        )
    
    def mergeTwoLists(self, l1, l2):
        dummy = tail = ListNode(0)
        while l1 and l2:
            if l1.val < l2.val:
                tail.next, l1 = l1, l1.next
            else:
                tail.next, l2 = l2, l2.next
            tail = tail.next
        tail.next = l1 or l2
        return dummy.next

def build_linked_list(arr):
    dummy = curr = ListNode(0)
    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next

def linked_list_to_list(node):
    res = []
    while node:
        res.append(node.val)
        node = node.next
    return res

lists = [[1,4,5],[1,3,4],[2,6]]
linked_lists = [build_linked_list(lst) for lst in lists]
merged = Solution().mergeKLists(linked_lists)
print(linked_list_to_list(merged))  
