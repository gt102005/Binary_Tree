class Node(object):
    def __init__ (self,data):
        self.data=data
        self.left=None
        self.right=None

class Connect(object):
    def __init__ (self):
        self.root=None
        self.id=-1
    def insert(self,data):
        self.id+=1
        if self.id>=len(data) or data[self.id]==-1:
            return
        new_node=Node(data[self.id])
        if self.root is None:
            self.root=new_node
        new_node.left=self.insert(data)
        new_node.right=self.insert(data)
        return new_node
    def get_root(self):
        return self.root
    def show(self,node):
        if node is None:
            return
        self.show(node.left)
        print(node.data,end=" ")
        self.show(node.right)

    def isSameTree(self, p, q):
        if q is None and p is None:
            return True
        if not p or not q:
            return False
        if q.data!=p.data:
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)


arr1=[1,2,-1,-1,3,-1,-1]
arr2=[1,2,-1,-1,3,-1,-1]

connect1=Connect()
connect2=Connect()

connect1.insert(arr1)
connect2.insert(arr2)

root1=connect1.get_root()
root2=connect2.get_root()

connect1.show(root1)
print()
connect2.show(root2)
print()

output=connect1.isSameTree(root1,root2)
print(output)

