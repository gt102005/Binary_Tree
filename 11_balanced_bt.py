class Node(object):
    def __init__(self,data):
        self.data=data
        self.left=None
        selfright=None

class Connect(object):
    def __init__(self):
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

    def balanced_BT(self,node):
        if node is None or node.data==-1:
            return 0
        left=self.balanced_BT(node.left)
        right=self.balanced_BT(node.right)
        if abs(left-right)>1:
            return False
        else:
            return True

arr=[1,2,3,4,-1,-1,4,3,-1,-1,2,-1,-1]
connect=Connect()
connect.insert(arr)
root=connect.get_root()
output=connect.show(root)
print()
temp=connect.balanced_BT(root)
print(temp)
