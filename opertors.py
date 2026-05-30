Python 3.14.4 (v3.14.4:23116f998f6, Apr  7 2026, 09:45:22) [Clang 17.0.0 (clang-1700.6.4.2)] on darwin
Enter "help" below or click "Help" above for more information.
>>> #arthemetic operators
>>> a=2
>>> b=3
>>> prinnt(a+b)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    prinnt(a+b)
NameError: name 'prinnt' is not defined. Did you mean: 'print'?
>>> print(a+b)
5
>>> print(a-b)
-1
>>> print(a*b)
6
>>> print(a//b)
0
>>> print(a/b)
0.6666666666666666
>>> print(a**b)
8
>>> print(a%b)
2
>>> #assignmenat operators
>>> a=5
>>> b=7
>>> print(a+=b)
SyntaxError: invalid syntax
>>> a+=b
>>> a
12
>>> a-=b
>>> 
>>> b
7
>>> a-=2
>>> a
3
>>> a*=5
>>> a
15
>>> b
7
>>> b*=5
>>> b
35
>>> a
15
>>> #comparision operators
>>> a=4
>>> b-=8
>>> a<b
True
>>> b>a
True
>>> a<=2
False
>>> a<=4
True
>>> b>=8
True
>>> a!=2
True
>>> b!=4
True
>>> a==4
True
>>> b==8
False
#logical operators
a=6
b=9
a<b and b>a
True
a>b amd b>a
SyntaxError: invalid syntax

a>b or b>a
True
a!=b or a==b
True
a!=b or a=b
SyntaxError: cannot assign to expression
not True
False
not False
True
#identify operators
a=6
if type(a) is int:
    print("correct")

    
correct
if type(a) is not int:
    print("wrong")

    





#membership operators
    
a=2,4,6,8,10,12
if 10 in a
SyntaxError: expected ':'
if 10 in a:
    print("yes there")

    
yes there
if 20 in a:
    prinnt("yes")

    

if 20 not in a
SyntaxError: expected ':'
if 20 not in a:
    print("correct")

    
correct
