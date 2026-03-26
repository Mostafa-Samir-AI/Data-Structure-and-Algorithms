"""
Lab 4: Hierarchical Data and Algorithmic Sorting
=================================================
Question 1: HR Org Chart (anytree) + Custom BST
Question 2: Bubble Sort, Selection Sort, Insertion Sort
"""

# =============================================================================
# QUESTION 1 — HR Org Chart & Security Index (BST)
# =============================================================================

# ── Part 1: Problem Statement ─────────────────────────────────────────────────

"""
PROBLEM STATEMENT
─────────────────
(a) Representing a multi-level management hierarchy with an Array/List:
    A flat list can store names but completely loses the parent–child
    RELATIONSHIPS between managers and their reports.  To find "who reports
    to the VP of Engineering", you'd need extra logic (parallel index arrays,
    dictionaries, etc.), making the code brittle and O(n) to navigate at every
    level.  There is no natural way to express branching — a list is inherently
    LINEAR, while an org chart is inherently a TREE.

(b) Searching for a specific employee ID in a massive, unsorted dataset:
    A linear search through a list is O(n): in the worst case you inspect every
    single element.  With 100,000 employees that means up to 100,000 comparisons
    per lookup.  A Binary Search Tree (BST) reduces this to O(log n) on average
    (~17 comparisons for 100,000 elements), because at each node you discard
    HALF of the remaining search space.
"""

# ── Part 2: HR Org Chart (anytree) ────────────────────────────────────────────

print("=" * 60)
print(" QUESTION 1 — Part 2: HR Org Chart (anytree)")
print("=" * 60)

try:
    from anytree import Node as AnyNode, RenderTree

    # Build the tree
    ceo = AnyNode("CEO: Alice")

    vp_eng  = AnyNode("VP Engineering: Bob",     parent=ceo)
    vp_mkt  = AnyNode("VP Marketing: Carol",     parent=ceo)
    vp_ops  = AnyNode("VP Operations: David",    parent=ceo)

    dir_be  = AnyNode("Director Backend: Eva",   parent=vp_eng)
    dir_fe  = AnyNode("Director Frontend: Frank",parent=vp_eng)
    dir_dig = AnyNode("Director Digital: Grace", parent=vp_mkt)
    dir_br  = AnyNode("Director Brand: Hank",    parent=vp_mkt)
    dir_log = AnyNode("Director Logistics: Iris",parent=vp_ops)
    dir_hr  = AnyNode("Director HR: Jack",       parent=vp_ops)

    print("\nOrg Chart:")
    for pre, _, node in RenderTree(ceo):
        print(f"  {pre}{node.name}")

except ImportError:
    print("\n  [Note] anytree not installed — showing manual ASCII tree instead.\n")
    ORG_CHART = """
                    CEO: Alice
           ┌──────────┼──────────┐
     VP Engineering  VP Marketing  VP Operations
       Bob              Carol          David
      ┌───┐            ┌───┐          ┌───┐
   Dir BE Dir FE  Dir Digital Dir Brand Dir Logistics Dir HR
    Eva  Frank      Grace      Hank       Iris         Jack
    """
    print(ORG_CHART)


# ── Part 3: Security Index — Custom BST ───────────────────────────────────────

print("\n" + "=" * 60)
print(" QUESTION 1 — Part 3: Custom Binary Search Tree")
print("=" * 60)

from collections import deque as Deque   # for level-order traversal

class TreeNode:
    """A single node in a Binary Search Tree."""
    def __init__(self, data):
        self.data  = data
        self.left  = None   # lesser values
        self.right = None   # greater values

    def __repr__(self):
        return f"TreeNode({self.data})"


class BinarySearchTree:
    """
    BST using Linked-List representation (nodes + pointers).
    BST Rule: left child < parent < right child.
    """

    def __init__(self):
        self.root = None

    # ── Insert ────────────────────────────────────────────────────────────────

    def insert(self, val):
        """
        Insert val maintaining the BST property.
        Average Time: O(log n)  |  Worst (skewed): O(n)
        """
        if self.root is None:
            self.root = TreeNode(val)
        else:
            self._insert_recursive(self.root, val)

    def _insert_recursive(self, node, val):
        if val < node.data:
            if node.left is None:
                node.left = TreeNode(val)
            else:
                self._insert_recursive(node.left, val)
        elif val > node.data:
            if node.right is None:
                node.right = TreeNode(val)
            else:
                self._insert_recursive(node.right, val)
        # Duplicate values are ignored (standard BST behaviour)

    # ── Traversals ────────────────────────────────────────────────────────────

    def inorder_traversal(self):
        """Left → Root → Right  →  produces SORTED output.  O(n)"""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)

    def preorder_traversal(self):
        """Root → Left → Right  →  useful for copying/serialising.  O(n)"""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.data)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder_traversal(self):
        """Left → Right → Root  →  useful for deletion/evaluation.  O(n)"""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.data)

    def level_order_traversal(self):
        """
        BFS using a Queue.  Visits nodes level by level.  O(n)
        (Uses collections.deque internally as a FIFO queue.)
        """
        if self.root is None:
            return []
        result = []
        queue = Deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.data)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result


# ── Data Entry ────────────────────────────────────────────────────────────────

bst = BinarySearchTree()
employee_ids = [50, 30, 70, 20, 40, 60, 80]
for eid in employee_ids:
    bst.insert(eid)
print(f"\nInserted IDs: {employee_ids}")

# ── Traversal Results ─────────────────────────────────────────────────────────

print("\nTraversal Results:")
print(f"  In-Order    (sorted!)  : {bst.inorder_traversal()}")
print(f"  Pre-Order   (insert)   : {bst.preorder_traversal()}")
print(f"  Post-Order  (delete)   : {bst.postorder_traversal()}")
print(f"  Level-Order (BFS)      : {bst.level_order_traversal()}")


# ── Part 4: Comparison ────────────────────────────────────────────────────────

BST_COMPARISON = """
╔══════════════════════════════════════════════════════════════════════╗
║         Part 4 — BST Traversal & Memory Comparison                 ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  1. TRAVERSAL OUTPUTS                                                ║
║                                                                      ║
║     In-Order   [20, 30, 40, 50, 60, 70, 80]  ← SORTED ASCENDING    ║
║     Pre-Order  [50, 30, 20, 40, 70, 60, 80]                         ║
║     Post-Order [20, 40, 30, 60, 80, 70, 50]                         ║
║                                                                      ║
║     In-Order solves the sorting problem because the BST property     ║
║     guarantees that visiting Left→Root→Right always yields values   ║
║     in ascending order — no extra comparison needed at traversal    ║
║     time.  Pre-Order outputs the ROOT first (useful for cloning the ║
║     tree in insertion order).  Post-Order outputs the ROOT last     ║
║     (useful for safely deleting or evaluating expression trees).    ║
║                                                                      ║
║  2. MEMORY REPRESENTATION                                            ║
║                                                                      ║
║     Linked-List Representation (what we built):                     ║
║       Each node is an independent heap object with data, left, right.║
║       Memory is scattered; pointer-chasing overhead.                 ║
║                                                                      ║
║     Array Representation (hypothetical):                             ║
║       For a node at index i:                                         ║
║         Left  child  →  index  2i + 1                               ║
║         Right child  →  index  2i + 2                               ║
║         Parent       →  index  (i - 1) // 2                         ║
║                                                                      ║
║       Root (index 0):                                                ║
║         Left  child = index 1  (value 30)                           ║
║         Right child = index 2  (value 70)                           ║
║                                                                      ║
║     PRIMARY DISADVANTAGE of array representation:                   ║
║       For a SPARSE or UNBALANCED tree the array wastes enormous      ║
║       amounts of memory.  A right-skewed BST of 7 nodes inserted    ║
║       as [10, 20, 30, 40, 50, 60, 70] would need an array of size   ║
║       2^7 − 1 = 127 slots, with most entries empty (None).          ║
║       The memory usage becomes O(2^h) where h is the tree height,   ║
║       compared to O(n) for the linked-list representation.          ║
╚══════════════════════════════════════════════════════════════════════╝
"""
print(BST_COMPARISON)


# =============================================================================
# QUESTION 2 — Sorting Algorithms
# =============================================================================

print("=" * 60)
print(" QUESTION 2 — Sorting Algorithms")
print("=" * 60)

# ── Part 1: Problem with Bubble Sort ─────────────────────────────────────────

"""
BUBBLE SORT — Core Problem
──────────────────────────
Bubble Sort compares EVERY adjacent pair in EVERY pass, even in
regions that are already sorted.  Its worst-case AND average-case time
complexity is O(n²).

Although Selection Sort shares the same O(n²) worst-case complexity,
Bubble Sort is generally considered worse for the following reason:

  • Bubble Sort performs O(n²) SWAPS in the worst case.
    Each swap is a 3-step operation (temp = a; a = b; b = temp).

  • Selection Sort performs only O(n) SWAPS (exactly n−1), because it
    finds the minimum for each position first and then swaps ONCE.

Memory writes are expensive (cache invalidation, memory bus traffic).
Minimising swaps matters in practice.  Bubble Sort's excessive swapping
makes it slower on real hardware even when the number of comparisons
is similar to Selection Sort.

The only scenario where Bubble Sort shines is the NEARLY SORTED case:
with an early-exit optimisation (if no swap occurred in a pass, the list
is already sorted), it can achieve O(n) on nearly-sorted input.
Without that flag, however, it always runs O(n²).
"""

# ── Part 2: Algorithm Implementations ────────────────────────────────────────

data = [85, 22, 14, 97, 53, 11, 41]

def bubble_sort(arr):
    """
    Repeatedly bubble the largest unsorted element to its correct position.
    Time:  O(n²) worst/average  |  O(n) best (with early-exit flag)
    Space: O(1)  — in-place (we sort a copy)
    """
    a = arr[:]
    n = len(a)
    swaps = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):        # Last i elements already in place
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:                    # Early exit: already sorted
            break
    print(f"  Bubble Sort    → {a}  | swaps: {swaps}")
    return a, swaps


def selection_sort(arr):
    """
    Find the minimum of the unsorted portion and place it at the front.
    Time:  O(n²) always  |  Space: O(1)
    """
    a = arr[:]
    n = len(a)
    swaps = 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:                   # Only swap if needed
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
    print(f"  Selection Sort → {a}  | swaps: {swaps}")
    return a, swaps


def insertion_sort(arr):
    """
    Build a sorted prefix one element at a time by shifting larger elements.
    Time:  O(n²) worst  |  O(n) best (already sorted)
    Space: O(1)
    """
    a = arr[:]
    n = len(a)
    shifts = 0
    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]               # Shift element right
            shifts += 1
            j -= 1
        a[j + 1] = key                    # Place key in correct slot
    print(f"  Insertion Sort → {a}  | shifts: {shifts}")
    return a, shifts


print(f"\nDataset: {data}\n")
bubble_sort(data)
selection_sort(data)
insertion_sort(data)


# ── Part 3: Edge Case — Nearly Sorted Array ───────────────────────────────────

print("\n── Part 3: Nearly Sorted Array ──")
nearly_sorted = [10, 20, 30, 40, 50, 5, 60]
print(f"\nDataset: {nearly_sorted}\n")

_, b_ops = bubble_sort(nearly_sorted)
_, s_ops = selection_sort(nearly_sorted)
_, i_ops = insertion_sort(nearly_sorted)


NEARLY_SORTED_ANALYSIS = f"""
╔══════════════════════════════════════════════════════════════════════╗
║      Part 3 — Written Analysis: Nearly Sorted [10,20,30,40,50,5,60]║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  Bubble Sort    swaps  : {b_ops:<3}                                       ║
║  Selection Sort swaps  : {s_ops:<3}                                       ║
║  Insertion Sort shifts : {i_ops:<3}  ← WINNER (fewest operations)        ║
║                                                                      ║
║  WHY INSERTION SORT WINS ON NEARLY SORTED INPUT                      ║
║  ─────────────────────────────────────────────                       ║
║  The "5" is the only element out of place — it just needs to travel  ║
║  from index 5 to index 0 (6 positions left).                         ║
║                                                                      ║
║  Insertion Sort's mechanism:                                         ║
║    It scans left-to-right.  For elements 10→20→30→40→50 the inner   ║
║    while-loop exits IMMEDIATELY (a[j] ≤ key already), so those cost  ║
║    exactly ZERO shifts each.  When it reaches "5", it shifts 50, 40, ║
║    30, 20, 10 one place to the right (5 shifts) and inserts 5 at     ║
║    index 0.  Then "60" costs zero shifts.  Total: {i_ops} shifts.          ║
║                                                                      ║
║  Bubble Sort:                                                         ║
║    "5" must bubble LEFT one position per pass.  It takes 5 passes   ║
║    for "5" to reach its correct position, producing {b_ops} swaps total.    ║
║    Even with the early-exit flag, multiple passes are needed.         ║
║                                                                      ║
║  Selection Sort:                                                      ║
║    Ignores existing order — it always scans the full unsorted region  ║
║    for the minimum, performing n−1 = {len(nearly_sorted)-1} swaps regardless of   ║
║    how sorted the array already is.  It cannot exploit sortedness.   ║
║                                                                      ║
║  CONCLUSION:                                                         ║
║  Insertion Sort is the algorithm of choice for nearly-sorted or      ║
║  small datasets because its inner loop terminates early when no      ║
║  shift is needed, giving it a best-case of O(n) on sorted input.     ║
╚══════════════════════════════════════════════════════════════════════╝
"""
print(NEARLY_SORTED_ANALYSIS)

print("Thank You")
