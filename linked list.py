# create a node & traverse node
class Node:
    def __init__(self,data):
     self.data = data
     self.next = None
a = Node(10)
b = Node(20)
c = Node(30)
a.next = b
b.next = c
current = a
while current:
   print(current.data)
   current = current.next

#reverse linked list
class Node:
   def __init__(self,data):
      self.data = data
      self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
def reverse_linked_list(head):
  prev = None
  current = head
  while current:
     next_node = current.next
     current.next = prev
     prev = current
     current = next_node
  return prev
def print_linked_list(head):
   current = head
   while current:
      print(current.data, end = " -> ")
      current = current.next
   print("None")
print("original linked list:")
print_linked_list(head)
head = reverse_linked_list(head)
print("reversed linked list:")
print_linked_list(head)

#middle of linked list
class Node:
   def __init__(self,data):
      self.data = data
      self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
head.next.next.next.next = Node(50)
slow = head
fast = head
while fast and fast.next:
   slow = slow.next
   fast = fast.next.next
print(slow.data)

#detect cycle
class Node:
   def __init__(self,data):
      self.data = data
      self.next = None
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
slow = head
fast = head
while fast and fast.next:
   slow = slow.next
   fast = fast.next.next
   if slow == fast:
      print(True)
      break
else:
      print(False)

