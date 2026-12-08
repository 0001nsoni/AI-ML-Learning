#given a list of roll number: [101,105,102,101,108,105,110]. print all unique roll nums in the list.
roll_List = [101,105,102,101,108,105,110]
s=set()
for i in roll_List:
    s.add(i)
print(s)

# given employee records in the form of a list of tuples wher each tuple contains:
# employee id,employee name,salary
# example - [(101,"Alice",500000),(102,"Bob",650000),(103,"Charlie,450000")]
# ask user to enter employeeId & search it inside records.
myList = [(101,"Alice",500000),(102,"Bob",650000),(103,"Charlie,450000")]
id = int(input("Enter id to find"))
x=False
for i in myList:
    if(i[0]==id):
        x=True
        break
if x:
    print('Found the id')
else:
    print('Not Found')