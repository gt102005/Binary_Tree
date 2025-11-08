class Node(object):
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
    
class Binary_Tree(object):
    def __init__(self):
        self.root=None
        self.id=-1
    def Insert(self,arr):
        self.id+=1
        if self.id>=len(arr) or arr[self.id]==-1:
            return None
        new_node=Node(arr[self.id])
        if self.root is None:
            self.root=new_node
        new_node.left=self.Insert(arr)
        new_node.right=self.Insert(arr)
        # return new_node
    
    def Preorder_Traversal(self,node):
        if node == None:
            return 
        print(node.data,end=" ")
        self.Preorder_Traversal(node.left)
        self.Preorder_Traversal(node.right)

    
bt=Binary_Tree()
arr=[23,35,43,56,34,65,8673,224,87,65,23]
root=bt.Insert(arr)
bt.Preorder_Traversal(root)
print()
