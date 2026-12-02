"""A Simple Binary Search Tree Object"""

from collections.abc import Iterable, Generator, MutableSet


class Node:
    """A node for usage in a binary search tree"""

    def __init__(self, value, parent = None, depth: int = 0):
        self.value = value
        self.parent = parent
        self.left = None
        self.right = None
        self.depth = depth

    def __eq__(self, other):
        return self.value == other

    def __lt__(self, other):
        return self.value < other

    def __gt__(self, other):
        return self.value > other

    def __le__(self, other):
        return self.value <= other

    def __ge__(self, other):
        return self.value >= other

    def __repr__(self):
        return (
            f"Node (value={self.value}, depth={self.depth},"
            + f" left={self.left.value}, right={self.right.value})"
        )

    def traverse(self, depths: bool = False):
        """Produce an in-order traversal of this node's children, yielding values or tuples of (value, depth) if depths is true"""
        # traverse the left side
        if depths:
            yield self.value, self.depth
        else:
            yield self.value
        # traverse the right side


class SearchTree(MutableSet):
    """A binary search tree"""

    def __init__(self, *args: Iterable) -> None:
        """Initialize a new binary search tree"""
        self._length = 0
        self._root = None
        for arg in args:
            if isinstance(arg, Iterable):
                for item in arg:
                    self.add(item)
            else:
                self.add(arg)

    def __repr__(self) -> str:
        return f"SearchTree({(item for item in self._root.traverse())})"

    def __contains__(self) -> bool:
        return False

    def __len__(self) -> int:
        return self._length

    def __iter__(self) -> Generator:
        yield from self._root.traverse()

    def add(self, value) -> None:
        """Insert a value into the tree"""
        current = self._root
        while True:
            if current.depth > 0:
                if value == current.value:
                    return
                elif value < current.value:
                    current = current.left
                elif value > current.value:
                    current = current.right
            break
        if value == current.value:
            return
        elif value < current.value:
            current.left = Node(value = value)
            current.depth += 1
            self._length += 1
        elif value > current.value:
            current.right = Node(value = value)
            current.depth += 1
            self._length += 1
        return

    def discard(self, value) -> None:
        """Remove a value from the tree"""
        return

    def pprint(self, file=None) -> None:
        """Print a simple visual representation of the binary search tree"""
        if self._root is None:
            print("", file=file)
        else:
            for value, depth in self._root.traverse(True):
                print(f"{'    ' * depth}{value}", file=file)
