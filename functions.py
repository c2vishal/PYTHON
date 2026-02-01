def max_of_three(a,b,c):
    if a>=b and a>=c:
        print(f"max no is{a}")
    elif b>=a and b>=c:
        print(f"max no is{b}")
    else:
        print(f"max no is{c}")
        return
    
max_of_three(23,45,12) 

#muliply all numbers in a list
def multiply(list,n):
    prod=1
    for i in range(0,n):
        prod=prod*list[i]
    return prod
list=[1,2,3,4]
n=len(list)
print(multiply(list,n))

#case counter
def caseCounter(string):
    lower=0
    upper=0
    for char in string:
        if string.isupper():
            upper=upper+1
        else:
            lower=lower+1
    dic={"upper_case":upper,"lower_case":lower}
    return dic
string="Hello World"
print(caseCounter(string))

#duplicate eliminator
def duplicateEliminator(list):
    new_list=set(list)
    print(new_list)
list=[1,2,2,3,4,4,5,5,6]
duplicateEliminator(list)

#square machine
def squaremachine(nlist):
    i =0
    while i<len(nlist):
        nlist[i]=nlist[i]**2
        i=i+1
    return nlist
list=[1,2,3,4,5]
print(squaremachine(list))

#dictionary decomposer
def dicDecomposer():
    dic={"firstName":"Nick","lastName":"McCullum"}
    print("The keys of the dictionary are: ",dic.items())
    print("The values of the dictionary are: ",dic.values())
dicDecomposer()