# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Example used in comments: 1 → 2 → 3 → 4, n = 2
        # Goal: remove 3 (2nd from the end) → 1 → 2 → 4

        # ---------- Step 1: add a dummy box in front ----------
        dummy = ListNode(100, head)  # fake box (value doesn't matter) pointing at head
                                     # D → 1 → 2 → 3 → 4
                                     # now even the first real box has a box before it,
                                     # so removing the head needs no special case

        # ---------- Step 2: set up two fingers with a gap of n ----------
        left, right = dummy, head    # left on D, right on 1
        for i in range(n):           # move right n steps ahead
            right = right.next
        # right is on 3; left (D) is now n + 1 boxes behind right

        # ---------- Step 3: move both together until right falls off the end ----------
        while right:                 # stop when right becomes None
            left = left.next         # both move 1 step, so the gap stays the same
            right = right.next
        # left: D → 1 → 2,  right: 3 → 4 → None
        # left is on 2, the box BEFORE the target (3)

        # ---------- Step 4: skip over the target box ----------
        left.next = left.next.next   # 2's arrow skips 3 and points at 4

        return dummy.next            # skip the fake box: 1 → 2 → 4
                                     # (don't return head: if head was removed, it's stale)