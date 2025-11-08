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
            return
        new_node=Node(arr[self.id])
        if self.root==None:
            self.root=new_node
        new_node.left=self.Insert(arr)
        new_node.right=self.Insert(arr)
        return new_node
    def Inorder(self,node):
        if node==None:
            return 
        self.Inorder(node.left)
        print(node.data,end=" ")
        self.Inorder(node.right)
        return node
arr=[23,424,34,-1,43,56,-1,34,-1]
bt=Binary_Tree()
x=bt.Insert(arr)
bt.Inorder(x)
print()
        
        
