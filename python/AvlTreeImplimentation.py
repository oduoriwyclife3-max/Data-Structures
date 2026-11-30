class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def get_height(self, node):
        return node.height if node else 0

    def get_balance(self, node):
        return self.get_height(node.left) - self.get_height(node.right) if node else 0

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def insert(self, root, key):
        # 1. Standard BST insertion
        if not root:
            return Node(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        # 2. Update height
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))

        # 3. Get balance factor
        balance = self.get_balance(root)

        # 4. Rebalance if unbalanced
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def print_tree(self, node, prefix="", is_left=True):
        """Prints the AVL tree visually with branch connectors and balance factors."""
        if node is not None:
            if node.right:
                self.print_tree(node.right, prefix + ("│   " if is_left else "    "), False)
            
            connector = "└── " if is_left else "┌── "
            bf = self.get_balance(node)
            print(f"{prefix}{connector}{node.key} (BF={bf})")
            
            if node.left:
                self.print_tree(node.left, prefix + ("    " if is_left else "│   "), True)


# Excecution
tree = AVLTree()
root = None
elements = [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]

for el in elements:
    root = tree.insert(root, el)

print("=== AVL Tree BEFORE inserting 44 ===")
tree.print_tree(root)

# Insert 44
root = tree.insert(root, 44)

print("\n=== AVL Tree AFTER inserting 44 ===")
tree.print_tree(root)
