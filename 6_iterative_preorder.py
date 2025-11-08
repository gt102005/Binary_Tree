class Stack(object):
    def __init__(self):
        self.head=-1
        self.sizee=100
        self.arr=[0]*self.sizee
    
    def push(self,data):
        self.head+=1
        self.arr[self.head]=data
        return 
    
    def pop(self):
        popped=self.arr[self.head]
        self.head-=1
        return popped

    def top(self):
        return self.arr[self.head]
    
    def size(self):
        return self.head+1

    def empty(self):
        if self.head==-1:
            return True
        else:
            return False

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
    
    def preOrder(self,root):
        stack=Stack()
        stack.push(root)
        print("Iterative Inorder ->>>",end=" ")
        while not stack.empty():
            current=stack.pop()
            print(current.data,end=" ")
            if current.right:
                stack.push(current.right)
            if current.left:
                stack.push(current.left)
        
  
bt=Binary_Tree()
arr=[1,2,4,-1,-1,5,-1,-1,3,6,-1,-1,7,-1,-1]
x=bt.insert(arr)
bt.preOrder(x)
print()