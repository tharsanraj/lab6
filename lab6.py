#find largest and smallest number(1)

l=[]
n=int(input("Enter your list length: "))
for i in range (n):
    elements = int(input("enter your elements: "))
    l.append(elements)
print(
heighest = l[0]
lowest = l[0]
for j in l:
    if j>heighest:
        heighest = j
print("heighest: ",heighest)
for k in l:
    if k<heighest:
        lowest=k
print("lowest: ",lowest)

-----------------------------------------------------------

#second largest number(2)

l=[]
num = int(input("Enter your list length: "))
for i in range(num):
    elements=int(input("Enter your elements: "))
    l.append(elements)
print(l)
largest = second=float('-inf')
for i in l:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i!= largest:
        second = largest
print("second largest : ",second)

#remove duplicate element(3)

l=[]
n = int(input("Enter your list length: "))
for i in range(n):
    elements=int(input("Enter elements"))
    l.append(elements)
print(l)
original = []
for num in l:
    if num not in original:
        original.append(num)
    print("After removing duplicate", original)


#reverse list(4)

l=[]
n = int(input("Enter your list length: "))
for i in range(n):
    elements=int(input("Enter elements: "))
    l.append(elements)
print(l)
reverse = []
for j in range(len(l)-1,-1,-1):
    reverse.append(l[j])
print("Reversed list: ",reverse


#common element in 2 list(6)
list1=[]
l1 = int(input("Enter your list length: "))
for i in range(l1):
    elements=int(input("Enter elements"))
    list1.append(elements)
print(list1)
list2=[]
l2 = int(input("Enter your list length: "))
for i in range(l2):
    elements=int(input("Enter elements"))
    list2.append(elements)
print(list2)
common =[]
for num in list1:
    if num in list2 and num not in common:
        common.append(num)
print("common elements: ",common)

#merge 2 list(7)

l1=[]
list1=int(input("enter your list length: "))
for i in range(list1):
    elements=int(input("Enter elements: "))
    l1.append(elements)
print(l1)
l2=[]
list2=int(input("Enter your list length: "))
for j in range(list2):
    elements=int(input("Enter elements: "))
    l2.append(elements)
print(l2)
merge = []
for k in list1:
    merge.append(k)
for m in list2:
    merge.append(m)
print("Merged: ",merge)

