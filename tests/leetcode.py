from collections import deque


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class RandomNode:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = [] if neighbors is None else neighbors


def linked(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def list_nodes(head):
    result, seen = [], set()
    while head is not None:
        assert id(head) not in seen, "Output linked list contains a cycle"
        seen.add(id(head))
        result.append(head)
        head = head.next
    return result


def values_of(head):
    return [node.val for node in list_nodes(head)]


def tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    parents = deque([root])
    children = iter(values[1:])
    while parents:
        parent = parents.popleft()
        for name in ("left", "right"):
            value = next(children, None)
            if value is not None:
                child = TreeNode(value)
                setattr(parent, name, child)
                parents.append(child)
    return root


def tree_values(root):
    result, seen = [], set()
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            result.append(None)
            continue
        assert id(node) not in seen, "Output tree reuses a node"
        seen.add(id(node))
        result.append(node.val)
        queue.extend((node.left, node.right))
    while result and result[-1] is None:
        result.pop()
    return result


def binary_nodes(root):
    nodes = {}
    stack = [root]
    while stack:
        node = stack.pop()
        if node is not None:
            nodes[node.val] = node
            stack.extend((node.left, node.right))
    return nodes


def random_linked(pairs):
    nodes = [RandomNode(value) for value, _ in pairs]
    for index, (_, target) in enumerate(pairs):
        if index + 1 < len(nodes):
            nodes[index].next = nodes[index + 1]
        if target is not None:
            nodes[index].random = nodes[target]
    return nodes[0] if nodes else None


def graph(adjacency):
    nodes = [GraphNode(index) for index in range(1, len(adjacency) + 1)]
    for node, neighbors in zip(nodes, adjacency, strict=True):
        node.neighbors.extend(nodes[label - 1] for label in neighbors)
    return nodes[0] if nodes else None


def graph_by_label(root):
    nodes = {}
    queue = deque([root] if root is not None else [])
    while queue:
        node = queue.popleft()
        if node.val in nodes:
            assert nodes[node.val] is node, "Two output nodes have the same label"
            continue
        nodes[node.val] = node
        queue.extend(node.neighbors)
    return nodes
