class Node(object):
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
    
class Binary_Tree(object):
    def __init__(self):
        self.root=None

    id =-1
    def Insert_Array(self,data):
        self.id+=1
        if self.id>=len(data) or data[self.id]==-1:
            return None
        new_node=Node(data[self.id])
        if self.root is None:
            self.root=new_node
        new_node.left=self.Insert_Array(data)
        new_node.right=self.Insert_Array(data)
        return self.root
    
 
        
    
    def Head(self):
        return self.root.data

bt=Binary_Tree()
arr=[10,20,30,40,50,60,70,80,90-1,-1]
bt.Insert_Array(arr)
print(bt.Head())
        
        