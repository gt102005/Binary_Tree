import queue
class Node(object):
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
    
class Binary_Tree(object):
    def __init__(self):
        self.root=None
        self.id=-1

    def insert(self,arr):
        self.id+=1
        if self.id>=len(arr) or arr[self.id]==-1:
            return None
        new_node=Node(arr[self.id])
        if self.root==None:
            self.root=new_node
        new_node.left=self.insert(arr)
        new_node.right=self.insert(arr)
        return new_node

    def levelOrderTraversal(self,data):
        q=queue.Queue(maxsize=20)
        q.put(self.root)
        while not q.empty():
            current=q.get()
            print(current.data,end=" ")
            if current.left:
                q.put(current.left)
            if current.right:
                q.put(current.right)



arr=[1,2,4,-1,-1,5,-1,-1,3,6,-1,-1,7,-1,-1]
bt=Binary_Tree()
x=bt.insert(arr)
bt.levelOrderTraversal(x)
print()