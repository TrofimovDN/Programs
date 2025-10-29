class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def build_tree_from_array(arr):
    """Строит дерево из массива по уровневому порядку, учитывая None"""
    if not arr:
        return None

    nodes = [None if val is None else Node(val) for val in arr]

    for i in range(len(arr)):
        if nodes[i] is not None:
            left_index = 2*i + 1
            right_index = 2*i + 2
            if left_index < len(arr):
                nodes[i].left = nodes[left_index]
            if right_index < len(arr):
                nodes[i].right = nodes[right_index]
    return nodes[0]  # корень дерева

def is_balanced(root):
    """Проверка сбалансированности"""
    def dfs(node):
        if not node:
            return 0, True
        lh, left_ok = dfs(node.left)
        rh, right_ok = dfs(node.right)
        height = max(lh, rh) + 1
        balanced = left_ok and right_ok and abs(lh - rh) <= 1
        return height, balanced
    return dfs(root)[1]
def is_bst(node, min_val=float('-inf'), max_val=float('inf')):
    """Проверка BST"""
    if node is None:
        return True
    if not (min_val < node.val < max_val):
        return False
    return is_bst(node.left, min_val, node.val) and is_bst(node.right, node.val, max_val)

def print_tree(node, level=0):
    """Печать дерева"""
    if node is not None:
        print_tree(node.right, level + 1)
        print("    " * level + str(node.val))
        print_tree(node.left, level + 1)

if __name__ == "__main__":
    raw = input("Введите элементы дерева через пробел (пустое = None): ").split()
    arr = [int(x) if x != "None" else None for x in raw]

    root = build_tree_from_array(arr)

    print("\nСтруктура дерева:")
    print_tree(root)

    print("\nПроверка сбалансированности:")
    print("Tree is ABS" if is_balanced(root) else "Tree is NOT ABS")
    print("\nПроверка BST:")
    print("Tree is BST" if is_bst(root) else "Tree is NOT BST")
    #
