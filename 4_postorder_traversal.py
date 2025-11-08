class Node(object):
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
    
class Binary_Tree(object):
    def __init__(self):
        self.root=None
        self.id=-1
    
    def Insert(self, arr):
        self.id+=1
        if self.id>=len(arr) or arr[self.id]==-1:
            return 
        new_node=Node(arr[self.id])
        if self.root==None:
            self.root=new_node
        new_node.left=self.Insert(arr)
        new_node.right=self.Insert(arr)
        return new_node

    def PostOrder(self,node):
        if node==None:
            return
        self.PostOrder(node.left)
        self.PostOrder(node.right)
        print(node.data,end=" ")
bt=Binary_Tree()
arr=[45,76,345,-1,-1,34,67,45,-1,34,-1,31,-1,-1]
x=bt.Insert(arr)
bt.PostOrder(x)
print()
