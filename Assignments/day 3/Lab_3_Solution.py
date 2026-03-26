"""
Lab 3: Queues -- Deques -- Built-in Data Structures
====================================================
E-commerce Backend Processing Engine
Phases 1 → 4
"""

from collections import deque

# =============================================================================
# PHASE 1 — Data Ingestion (Native Data Structures)
# =============================================================================
print("=" * 60)
print(" PHASE 1 — Data Ingestion")
print("=" * 60)

# ── 1. Strings & Lists ────────────────────────────────────────────────────────

raw_log = (
    "OrderID,CustomerName,Item,Priority\n"
    "1001,Ahmed,Laptop,Normal\n"
    "1002,Sara,Mouse,VIP\n"
    "1003,Ahmed,Keyboard,Normal\n"
    "1004,Omar,Monitor,Normal\n"
    "1005,Lena,Headphones,VIP\n"
    "1006,Yara,Webcam,Normal\n"
    "1007,Omar,USB Hub,Normal\n"
    "1008,Sara,Desk Lamp,Normal\n"
    "1009,Karim,SSD,VIP\n"
    "1010,Yara,Mouse Pad,Normal"
)

# Split into lines; skip the header row
lines = raw_log.strip().split("\n")
header = lines[0]
order_lines = lines[1:]            # 10 order strings

# Split each line into its parts  →  list of lists
parsed_rows = [line.split(",") for line in order_lines]

print(f"\nParsed {len(parsed_rows)} orders from raw log.")

# ── 2. Tuples — immutable order records ───────────────────────────────────────

# Each tuple: (order_id, customer_name, item, priority)
order_tuples = [
    (int(row[0]), row[1], row[2], row[3])
    for row in parsed_rows
]
print("\nSample order tuple:", order_tuples[0])

# ── 3. Sets — unique customers ────────────────────────────────────────────────

unique_customers = {order[1] for order in order_tuples}
print(f"\nDistinct customers today: {len(unique_customers)}  →  {unique_customers}")

# ── 4. Dictionaries — orders batched by priority ─────────────────────────────

order_batches = {"Normal": [], "VIP": []}

for order in order_tuples:
    priority = order[3]                  # 4th element is priority
    order_batches[priority].append(order)

# ── 5. Ranges — sequential test Order IDs ────────────────────────────────────

test_order_ids = list(range(9000, 9005))   # [9000, 9001, 9002, 9003, 9004]
print(f"\nTest Order IDs (range 9000–9004): {test_order_ids}")

# ── Self-Check 1 ──────────────────────────────────────────────────────────────

print("\n── Self-Check 1 ──")
print("Dictionary keys:", list(order_batches.keys()))
print("Unique customer count:", len(unique_customers))
print("Normal orders:", len(order_batches["Normal"]))
print("VIP orders   :", len(order_batches["VIP"]))


# =============================================================================
# PHASE 2 — Standard Processing Line (Custom Single-Ended Queue)
# =============================================================================
print("\n" + "=" * 60)
print(" PHASE 2 — Custom Linked-List Queue (FIFO)")
print("=" * 60)

# ── Node ──────────────────────────────────────────────────────────────────────

class Node:
    """Holds one order tuple and a pointer to the next node."""
    def __init__(self, order):
        self.data = order
        self.next = None

# ── Custom Queue ──────────────────────────────────────────────────────────────

class StandardOrderQueue:
    """
    FIFO queue built on a singly linked list.
    Maintains head (dequeue end) and tail (enqueue end) pointers
    so both operations are O(1).
    """

    def __init__(self):
        self.head = None     # Front of the queue  (next to be served)
        self.tail = None     # Back of the queue   (most recently added)
        self._size = 0

    def enqueue(self, order):
        """
        Add an order to the REAR of the queue.

        Time Complexity : O(1) — direct tail insertion.
        Space Complexity: O(1) — one new Node per call.
        """
        new_node = Node(order)
        if self.tail is None:        # Empty queue
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        """
        Remove and return the order at the FRONT of the queue.

        Time Complexity : O(1) — direct head removal.
        Space Complexity: O(1).
        """
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        order = self.head.data
        self.head = self.head.next
        if self.head is None:        # Queue is now empty
            self.tail = None
        self._size -= 1
        return order

    def peek(self):
        """Return the front order without removing it.  O(1)."""
        if self.is_empty():
            return None
        return self.head.data

    def is_empty(self):
        """Return True if the queue has no orders.  O(1)."""
        return self.head is None

    def __len__(self):
        return self._size


# ── Integration: enqueue all Normal orders ────────────────────────────────────

normal_queue = StandardOrderQueue()
for order in order_batches["Normal"]:
    normal_queue.enqueue(order)

print(f"\nEnqueued {len(normal_queue)} Normal orders.")
print("Front of queue (peek):", normal_queue.peek())

# ── Self-Check 2 ──────────────────────────────────────────────────────────────

print("\n── Self-Check 2 — Processing Normal Orders (FIFO order) ──")
while not normal_queue.is_empty():
    print(" Processed:", normal_queue.dequeue())


# =============================================================================
# PHASE 3 — VIP Routing & History (Custom Deque + Built-in collections.deque)
# =============================================================================
print("\n" + "=" * 60)
print(" PHASE 3 — VIP Routing & History")
print("=" * 60)

# ── Custom Linked-List Deque ──────────────────────────────────────────────────

class DLNode:
    """
    Doubly-linked node used by VIPDeque.
    WHY DOUBLY LINKED?
      add_front() needs to update both the new node's next AND the old
      head's prev pointer.  With a singly-linked node we would have
      no prev pointer, making add_rear() + remove_front() fine (O(1))
      but add_front() would require an extra step to update linkage
      correctly.  Doubly-linked nodes keep ALL four operations at O(1).
    """
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class VIPDeque:
    """
    Double-ended queue (Deque) built on a doubly linked list.
    Supports O(1) insertion and removal at both ends.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_front(self, order):
        """Insert a VIP order at the FRONT.  O(1)."""
        node = DLNode(order)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self._size += 1

    def add_rear(self, order):
        """Insert a standard order at the REAR.  O(1)."""
        node = DLNode(order)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self._size += 1

    def remove_front(self):
        """Remove and return the order at the FRONT.  O(1)."""
        if self.head is None:
            raise IndexError("remove from empty deque")
        data = self.head.data
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        self._size -= 1
        return data

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self._size


# ── Built-in recent_history deque (maxlen=5) ──────────────────────────────────

recent_history = deque(maxlen=5)

# ── Simulation ────────────────────────────────────────────────────────────────

vip_deque = VIPDeque()

# 3 standard orders added to the rear
standard_sample = order_batches["Normal"][:3]
for order in standard_sample:
    vip_deque.add_rear(order)
    print(f"  [rear +] {order[2]} ({order[1]})")

# A VIP order arrives → injected at the front
vip_order = order_batches["VIP"][0]
vip_deque.add_front(vip_order)
print(f"\n  [VIP! front +] {vip_order[2]} ({vip_order[1]}) ← PUSHED TO FRONT")

# Add two more VIP orders for a total of 6 items to process
for vip in order_batches["VIP"][1:]:
    vip_deque.add_rear(vip)

print(f"\n  Deque size before processing: {len(vip_deque)}")

# Process (remove) 6 orders, feeding each into recent_history
print("\n  Processing 6 orders:")
for _ in range(min(6, len(vip_deque))):
    processed = vip_deque.remove_front()
    recent_history.append(processed)
    print(f"    → Processed: {processed}")

# ── Self-Check 3 ──────────────────────────────────────────────────────────────

print("\n── Self-Check 3 — recent_history (last 5 only) ──")
for entry in recent_history:
    print(" ", entry)
print(f"  (maxlen=5, oldest entry automatically dropped when 6th was added)")


# =============================================================================
# PHASE 4 — Architectural Comparison & Complexity Analysis
# =============================================================================
print("\n" + "=" * 60)
print(" PHASE 4 — Architectural Comparison")
print("=" * 60)

