class Node(object):
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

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
    def total_nodes(self,node):
        if node is None:
            return 0
        left=self.total_nodes(node.left)
        right=self.total_nodes(node.right)
        return 1+(left+right)

arr=[2,1,-1,-1,3,4,5,6,-1,-1,-1]
connect=Connect()
connect.insert(arr)
node=connect.get_root()
connect.show(node)
total_count=connect.total_nodes(node)
print()
print(total_count)

