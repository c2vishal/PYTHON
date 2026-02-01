for i in range(10):
    print(i)
#print number from 1 to 5
for i in range (1,6):
    print(i)

#print even numbers from 2 to 10
for i in range (2,10,2):
    print(i)

#print squares of numbers from 1 to 5
for i in range(1,6):
    print(i*i)   
#print sum of first 10 natural numbers
sum=0
for i in range(1,11):
    sum=sum+i
print(sum)    
#REVERSE A STRING
name="Python"
for i in range(len(name)-1,-1,-1):
    print(name[i],end="")
#count number of vowels
word="education"
count=0
for i in range(0,len(word)-1):
    if(word[i]=="a"or word[i]=="e"or word[i]=="i"or word[i]=="o"or word[i]=="u"):
        count=count+1    
print(count)        

#fibonacci series
number=10
a=0
b=1
c=0
print(a)
print(b)
for i in range(0,10-2):
    c=a+b
    a=b
    b=c
    print(c)

#factorial of a number   
num=5
fac=1
for i in range(1,num+1):
    fac=fac*i  
print(fac)    

#check prime number
num=10
for i in range(2,num-1):
    if(num%i==0):
        print("not prime")
        break
else:
    print("prime")

#count frequency of each character in a string   
from collections import Counter
word="programming"
print(Counter(word))

            
