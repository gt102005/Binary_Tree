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

class BT(object):
    def __init__(self):
        self.root=None
        self.id=-1

    def insert(self,arr):
        self.id+=1
        if self.id>=len(arr) or arr[self.id]==-1:
            return None
        new_node=Node(arr[self.id])
        if self.root==None:
            self.root=None
        new_node.left=self.insert(arr)
        new_node.right=self.insert(arr)
        return new_node
    
    def postOrder(self,root):
        output=[]
        stack1=Stack()
        stack2=Stack()
        stack1.push(root)
        while not stack1.empty():
            current=stack1.pop()
            if current.left:
                stack1.push(current.left)
            if current.right:
                stack1.push(current.right)
            stack2.push(current.data)
        while not stack2.empty():
            output.append(stack2.pop())
        return output


arr=[1,2,4,-1,-1,5,-1,-1,3,6,-1,-1,7,-1,-1]
bt=BT()
x=bt.insert(arr)
output=bt.postOrder(x)
print(output)

