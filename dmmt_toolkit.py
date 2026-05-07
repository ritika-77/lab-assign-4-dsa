# =========================
# TASK 1: BINARY SEARCH TREE
# =========================

class BSTNode:

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    # INSERT
    def insert(self, key):

        self.root = self._insert(self.root, key)

    def _insert(self, node, key):

        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)

        elif key > node.key:
            node.right = self._insert(node.right, key)

        return node

    # SEARCH
    def search(self, key):

        return self._search(self.root, key)

    def _search(self, node, key):

        if node is None:
            return False

        if node.key == key:
            return True

        if key < node.key:
            return self._search(node.left, key)

        return self._search(node.right, key)

    # INORDER TRAVERSAL
    def inorder_traversal(self):

        self._inorder(self.root)
        print()

    def _inorder(self, node):

        if node:

            self._inorder(node.left)
            print(node.key, end=" ")
            self._inorder(node.right)

    # DELETE
    def delete(self, key):

        self.root = self._delete(self.root, key)

    def _delete(self, node, key):

        if node is None:
            return node

        if key < node.key:

            node.left = self._delete(node.left, key)

        elif key > node.key:

            node.right = self._delete(node.right, key)

        else:

            # CASE 1: NO CHILD
            if node.left is None and node.right is None:
                return None

            # CASE 2: ONE CHILD
            elif node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # CASE 3: TWO CHILDREN
            temp = self.find_min(node.right)

            node.key = temp.key

            node.right = self._delete(node.right, temp.key)

        return node

    def find_min(self, node):

        current = node

        while current.left is not None:
            current = current.left

        return current


# =========================
# TASK 2: GRAPH + BFS + DFS
# =========================

class Graph:

    def __init__(self):

        self.graph = {}

    # ADD EDGE
    def add_edge(self, start, end, weight):

        if start not in self.graph:
            self.graph[start] = []

        self.graph[start].append((end, weight))

    # PRINT GRAPH
    def print_graph(self):

        print("\nAdjacency List:\n")

        for node in self.graph:

            print(node, "->", self.graph[node])

    # BFS
    def bfs(self, start):

        visited = []
        queue = []

        visited.append(start)
        queue.append(start)

        print("\nBFS Traversal:")

        while queue:

            node = queue.pop(0)

            print(node, end=" ")

            for neighbour, weight in self.graph.get(node, []):

                if neighbour not in visited:

                    visited.append(neighbour)
                    queue.append(neighbour)

        print()

    # DFS
    def dfs(self, start):

        visited = set()

        print("\nDFS Traversal:")

        self._dfs_recursive(start, visited)

        print()

    def _dfs_recursive(self, node, visited):

        visited.add(node)

        print(node, end=" ")

        for neighbour, weight in self.graph.get(node, []):

            if neighbour not in visited:

                self._dfs_recursive(neighbour, visited)


# =========================
# MAIN PROGRAM
# =========================

print("\n========== BST OPERATIONS ==========\n")

bst = BST()

# INSERTION
numbers = [50, 30, 70, 20, 40, 60, 80]

print("Inserting Numbers:")
print(numbers)

for num in numbers:
    bst.insert(num)

print("\nInorder Traversal:")
bst.inorder_traversal()

# SEARCH
print("\nSearch 20:", bst.search(20))
print("Search 90:", bst.search(90))

# DELETE LEAF NODE
print("\nDeleting Leaf Node: 20")
bst.delete(20)

print("Inorder Traversal After Deleting 20:")
bst.inorder_traversal()

# CREATE ONE CHILD CASE
bst.insert(65)

print("\nInserted 65")

print("Deleting Node With One Child: 60")
bst.delete(60)

print("Inorder Traversal After Deleting 60:")
bst.inorder_traversal()

# DELETE TWO CHILD NODE
print("\nDeleting Node With Two Children: 30")
bst.delete(30)

print("Inorder Traversal After Deleting 30:")
bst.inorder_traversal()


# =========================
# GRAPH TESTING
# =========================

print("\n========== GRAPH OPERATIONS ==========")

g = Graph()

# ADD EDGES
g.add_edge("A", "B", 2)
g.add_edge("A", "C", 4)
g.add_edge("B", "D", 7)
g.add_edge("B", "E", 3)
g.add_edge("C", "E", 1)
g.add_edge("D", "F", 5)
g.add_edge("E", "D", 2)
g.add_edge("E", "F", 6)
g.add_edge("C", "F", 8)

# PRINT GRAPH
g.print_graph()

# BFS
g.bfs("A")

# DFS
g.dfs("A")