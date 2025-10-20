class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None



class DoctorTree:
    def __init__(self):
        self.root = None
    
    def _find(self, current, name):
        if current is None:
            return None
        if current.name == name:
            return current
        
        left_result = self._find(current.left, name)
        if left_result:
            return left_result
        return self._find(current.right, name)
    
    def insert(self, parent_name, child_name, side):
        if self.root is None:
            print("Error: The tree is empty. Set a root doctor before inserting others.")
            return
       
        parent_node = self._find(self.root, parent_name)
       
        if parent_node is None:
            print(f"Error: Parent doctor '{parent_name}' not found in the tree")
            return
        if side.lower() not in ["left", "right"]:
            print(f"Error: Invalid side. Please use 'left' or 'right'.")
            return

        new_node = DoctorNode(child_name)

        if side.lower() == "left":
            if parent_node.left is None:
                parent_node.left = new_node
            else:
                print(f"Warning: Left side of '{parent_name}' is already occupied.")
        else:
            if parent_node.right is None:
                parent_node.right = new_node
            else:
                print(f"Warning: Right side of '{parent_name}' is already occupied.")

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)
    
    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)
    
    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]



# Test your DoctorTree and DoctorNode classes here
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Craft")

    tree.insert("Dr. Craft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Craft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print("Preorder:", tree.preorder(tree.root))
    print("Inorder:", tree.inorder(tree.root))
    print("Postorder:", tree.postorder(tree.root))
    
    tree.insert("Dr. Unknown", "Dr. Lee", "left")
    tree.insert("Dr. Craft", "Dr. Hsu", "middle") 
    tree.insert("Dr. Phan", "Dr. Another", "left") 
    


# Design Memo 

'''
Using a tree makes sense for the doctor structure because it clearly shows the hierarchy.
Each doctor can have multiple reports, but only one supervisor, which is how an actual hospital hierarchy works.
Its very easy to see the chain of command and move subtrees around if someone leaves or changes roles.

Traversal methods are very situation specific. Preorder is good for when you want to handle the manager before their team.
Inorder is for when things need to be a specific order, like alphabetically or seniority. 
Postorder works for when you need to process the team first and then the manager, like during a performnace review.

For the emergency room, a heap is perfect because it keeps the most urgent patient at the top.
New patients can be added, and the heap automatically reorders itself so the staff always knows who needs attention first.'''