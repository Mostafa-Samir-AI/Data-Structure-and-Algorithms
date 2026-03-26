"""
Lab 2: Doubly Linked Lists -- Stacks
=====================================
Question 1: The "Browser Navigator" System
Question 2 (Bonus): The "Under the Hood" - AST & Bytecode
"""

# =============================================================================
# QUESTION 1: The "Browser Navigator" System
# =============================================================================

# ── Part A: The Node Structure ────────────────────────────────────────────────

class DoublyNode:
    """A single node in a Doubly Linked List."""
    def __init__(self, data):
        self.data = data        # Stores the URL
        self.next = None        # Pointer to the next node
        self.prev = None        # Pointer to the previous node

    def __repr__(self):
        return f"DoublyNode({self.data!r})"


# ── Part B & C: The BrowserNavigator (DLL + Stack) ───────────────────────────

class BrowserNavigator:
    """
    Simulates a web browser's tab management using:
      - A Doubly Linked List  → stores all currently open tabs.
      - A Python list as Stack → stores recently closed tabs (LIFO).

    The 'current' pointer tracks the active tab (last added by default).
    """

    def __init__(self):
        self.head = None                  # First tab in the list
        self.tail = None                  # Last tab in the list
        self.current = None               # Currently active tab
        self.closed_tabs_stack = []       # Stack for closed tabs (LIFO)
        self._size = 0

    # ── Part B ──────────────────────────────────────────────────────────────

    def add_tab(self, url: str) -> None:
        """
        Adds a new tab at the END of the doubly linked list.

        Time Complexity : O(1) — we always hold a tail pointer.
        Space Complexity: O(1) — one new node.
        """
        new_node = DoublyNode(url)
        if self.head is None:             # Empty list → first tab
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail     # Link backward
            self.tail.next = new_node     # Link forward
            self.tail = new_node          # Advance tail
        self.current = new_node           # Newly added tab becomes active
        self._size += 1
        print(f"  [+] Opened tab: {url}")

    def display_tabs(self) -> None:
        """Traverse forward and print all open tabs."""
        if self.head is None:
            print("  No open tabs.")
            return
        tabs = []
        node = self.head
        while node:
            marker = " ← (current)" if node is self.current else ""
            tabs.append(f"{node.data}{marker}")
            node = node.next
        print("  Open tabs:", " | ".join(tabs))

    # ── Part C ──────────────────────────────────────────────────────────────

    def close_current_tab(self) -> None:
        """
        Removes the current node from the DLL and PUSHES its URL onto
        the closed_tabs_stack.

        Time Complexity : O(1) — direct pointer manipulation; no traversal.
        Space Complexity: O(1) — we only move a reference to the stack.
        """
        if self.current is None:
            print("  No tab to close.")
            return

        url = self.current.data
        node = self.current

        # Re-wire the surrounding nodes
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next         # Removed head

        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev         # Removed tail

        # Move current to the previous tab (or next if at head)
        self.current = node.prev if node.prev else node.next

        # PUSH onto the stack
        self.closed_tabs_stack.append(url)
        self._size -= 1
        print(f"  [-] Closed tab: {url}  (pushed to stack)")

    def restore_last_closed(self) -> None:
        """
        POPS the most-recently-closed URL from the stack and re-adds it
        to the linked list.

        Time Complexity : O(1) — list.pop() and add_tab() are both O(1).
        Space Complexity: O(1).
        """
        if not self.closed_tabs_stack:
            print("  Stack is empty — no closed tab to restore.")
            return
        url = self.closed_tabs_stack.pop()   # POP (LIFO)
        print(f"  [↩] Restoring tab: {url}")
        self.add_tab(url)

    def peek_stack(self) -> None:
        """Show what tab would be restored next without popping."""
        if self.closed_tabs_stack:
            print(f"  [stack top] → {self.closed_tabs_stack[-1]}")
        else:
            print("  Stack is empty.")



# ── Demo 
print("=" * 60)
print(" QUESTION 1 — Browser Navigator Demo")
print("=" * 60)

browser = BrowserNavigator()

# Open some tabs
browser.add_tab("https://google.com")
browser.add_tab("https://github.com")
browser.add_tab("https://stackoverflow.com")
browser.add_tab("https://youtube.com")

print("\nAll open tabs:")
browser.display_tabs()

# Close current (youtube)
print("\nClosing current tab (youtube)...")
browser.close_current_tab()
browser.display_tabs()

# Close current (stackoverflow)
print("\nClosing current tab (stackoverflow)...")
browser.close_current_tab()
browser.display_tabs()

# Peek at what we can restore
print("\nPeeking at closed-tab stack:")
browser.peek_stack()

# Restore last closed
print("\nRestoring last closed tab...")
browser.restore_last_closed()
browser.display_tabs()

# Restore again
print("\nRestoring one more tab...")
browser.restore_last_closed()
browser.display_tabs()

print(COMPLEXITY_ANALYSIS)


# =============================================================================
# QUESTION 2 (BONUS): The "Under the Hood" — AST & Bytecode
# =============================================================================

import ast
import dis
import math

print("=" * 60)
print(" QUESTION 2 (BONUS) — Under the Hood")
print("=" * 60)

# ── The Function ─────────────────────────────────────────────────────────────

def calculate_area(radius):
    """Returns the area of a circle: π * r²"""
    return math.pi * radius ** 2


# ── Phase 1: AST ─────────────────────────────────────────────────────────────

source_code = """
def calculate_area(radius):
    return math.pi * radius ** 2
"""

print("\n── Phase 1: Abstract Syntax Tree (AST) ──\n")
tree = ast.parse(source_code)
print(ast.dump(tree, indent=2))

print("\n── Identified BinOp Nodes ──")
for node in ast.walk(tree):
    if isinstance(node, ast.BinOp):
        op_name = type(node.op).__name__
        print(f"  BinOp  operator={op_name}  "
              f"left={ast.dump(node.left)[:50]}  "
              f"right={ast.dump(node.right)[:50]}")

"""
AST Explanation:
  Two BinOp nodes are created:
  1. BinOp(Mult)  → represents  math.pi * (...)
  2. BinOp(Pow)   → represents  radius ** 2

  The AST is the compiler's structured, tree-form representation of the
  source code BEFORE any execution happens.
"""

# ── Phase 2: Bytecode ────────────────────────────────────────────────────────

print("\n── Phase 2: Bytecode (dis.dis) ──\n")
dis.dis(calculate_area)

print("""
── Analysis of Key Bytecode Instructions ──

  LOAD_CONST  3.14159...   → Pushes the constant π onto the value stack.
                             (Python pre-computes math.pi at import time;
                              the compiler stores it as a constant.)

  BINARY_OP   **           → Pops 'radius' and '2' from the stack,
                             computes radius**2, and pushes the result.

  BINARY_OP   *            → Pops π and radius**2 from the stack,
                             computes their product, and pushes the result.

  RETURN_VALUE             → Pops the top of the stack (the area) and
                             returns it to the caller.

  Execution order mirrors the AST: inner operations (Pow) are resolved
  before outer ones (Mult), matching standard mathematical precedence.
""")

print("Thank You")
