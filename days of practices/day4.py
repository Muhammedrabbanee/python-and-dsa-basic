#Reverse linked list

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
first = Node(10)
second = Node(20)
third = Node(30)

first.next = second
second.next = third

temp = first
while temp:
    print(temp.data, end=" -> ")
    temp = temp.next

print("None")

#Merge Two Sorted Lists

def merge_lists(list1, list2):
    result = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1

    result.extend(list1[i:])
    result.extend(list2[j:])

    return result
list1 = [1, 2, 4]
list2 = [1, 3, 4]
print("List 1:", list1)
print("List 2:", list2)
print("Merged List:", merge_lists(list1, list2))

#Add Two Numbers

def addTwoNumbers(num1, num2):
    return num1 + num2

num1 = 342
num2 = 465

result = addTwoNumbers(num1, num2)

print("First Number:", num1)
print("Second Number:", num2)
print("Sum:", result)