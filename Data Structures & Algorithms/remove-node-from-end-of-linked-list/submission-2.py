# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Example used in comments: 1 → 2 → 3 → 4, n = 2
        # Goal: remove 3 (2nd from the end) → 1 → 2 → 4

        # ---------- Step 1: count the length ----------
        fast = head            # finger on the first box
        count = 1              # we're already on box 1
        while fast.next:       # stop on the LAST box (not after it)
            fast = fast.next   # move to the next box
            count += 1         # one more box counted
        # count = 4

        # ---------- Step 2: special case, removing the first box ----------
        if n == count:         # nth from the end is the first box
            return head.next   # no box before it, so the new head is just the 2nd box
                               # (for [5], n = 1 this returns None, i.e. an empty list)

        # ---------- Step 3: walk to the box BEFORE the one to remove ----------
        frontcount = count - n - 1   # steps from head to the box before the target
                                     # here: 4 - 2 - 1 = 1 step
        slow = head                  # finger on the first box
        while frontcount > 0:        # take frontcount steps
            slow = slow.next
            frontcount -= 1
        # slow is now on 2 (just before 3)

        # ---------- Step 4: skip over the target box ----------
        slow.next = slow.next.next   # 2's arrow skips 3 and points at 4
                                     # 3 is no longer linked in

        return head                  # head is still on 1: 1 → 2 → 4