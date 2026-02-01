#lists
age=25
is_licence=True
my_list=["vishal",22,age,True,is_licence,"alisha"]
my_list[0]
my_list[1:]
my_list[-1]
my_list[-1]="rocky"
my_list.append("balboa")
my_list.insert(2,"yadav")
my_list.remove(True)
del my_list[3]
print(my_list)
len(my_list)
my_list.append("yadav")
my_list.count("yadav")

num=[1,2,5,4,2,8,6,4,2]
num.sort()
print(num)

#dictionaries
person={"name":"vishal","age":22,"is_student":True}
print(person.keys())
print(person.values())
print(person.items())
if "age" in person:
    print("age is present")

person.update({"age":23,"is_student":False})   
print(person)

#tuples
coordinates=(10,20)
print(coordinates[0])
#single element tuple
single_element_tuple=(5,)

#sets
my_set={1,2,3,4,5,5,4,3}
fruits=set(["apple","banana","orange","apple"])
print(my_set)
print(fruits)