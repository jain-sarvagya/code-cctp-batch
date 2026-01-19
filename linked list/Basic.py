# How to create Linked List in Python

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
a=Node(10)
b=Node(20)
c=Node(30)

a.next=b
b.next=c
head=a
# print(head.data)   #10
# print(head.next.data)  #20
# print(head.next.next.data) #30
# print(head.next.next.next)  #None

# Traversing a linked list

curr=head
while curr!=None:
    print(curr.data,end=" ")
    curr=curr.next


# insertion at the beginning of linked list

newnode=Node(5)
newnode.next=head

