class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def insert(root, val):
    """Вставка элемента в BST"""
    if root is None:
        return Node(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root


def build_bst(arr):
    """Строит BST из массива чисел"""
    root = None
    for val in arr:
        root = insert(root, val)
    return root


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


def print_tree(node, level=0):
    """Печать дерева боком"""
    if node is not None:
        print_tree(node.right, level + 1)
        print("    " * level + str(node.val))
        print_tree(node.left, level + 1)



# Демонстрация 

if __name__ == "__main__":
    # ввод значений вручную
    arr = list(map(int, input("Введите элементы дерева через пробел: ").split()))
    root = build_bst(arr)

    print("\nСтруктура дерева:")
    print_tree(root)

    print("\nПроверка сбалансированности:")
    print("Tree is ABS" if is_balanced(root) else "Tree is NOT ABS")

#пример сбалансированное дерево 10 5 15 3 7 12 18
#пример несбалансированного дерева 10 5 3 2 1
