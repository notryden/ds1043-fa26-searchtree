"""A Simple Binary Search Tree Object"""


class Node:
    def __init__(self, value: int = None, parent=None, depth: int = 0):
        self.value: int = value
        self.parent: Node = parent
        self.left: Node = None
        self.right: Node = None
        self.depth: int = depth

    def __repr__(self) -> str:
        return ""

    def __eq__(self, other) -> bool:
        return self.value == other

    def __lt__(self, other) -> bool:
        return self.value < other

    def __gt__(self, other) -> bool:
        return self.value > other

    def __le__(self, other) -> bool:
        return self.value <= other

    def __ge__(self, other) -> bool:
        return self.value >= other

    def traverse(self, depths: bool = False):
        return


class SearchTree:
    def __init__(self, *args):
        self._root = Node
        self._length = 0

    def __repr__(self) -> str:
        return ""

    def insert(self, value):
        return

    def pprint(self):
        return
