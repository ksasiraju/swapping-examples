Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=5
b=3
print("the product is{}".format(c))
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    print("the product is{}".format(c))
NameError: name 'c' is not defined
c=a*b
print("the product is{}".format(c))
the product is15
print(f"the product is {c}")
the product is 15
#swapping of two numbers
a=6
b=7
a+b,a-b
(13, -1)
a-b;a+b
-1
13
c=a+b
c=b-a
print(c)
1
a,b=b,a
a=6
b=7
a,b=b,a
print(a,b)
7 6
a+b,b+a
(13, 13)
#%d aply with do swapping of two numbers
a = 10
b = 20

print("Before swapping: a = %d, b = %d" % (a, b))

# Swapping logic
a, b = b, a

print("After swapping: a = %d, b = %d" % (a, b))
SyntaxError: multiple statements found while compiling a single statement
print("Before swapping: a = %d, b = %d" % (a, b))
Before swapping: a = 7, b = 6
a, b = b, a

print("After swapping: a = %d, b = %d" % (a, b))
After swapping: a = 6, b = 7
a=10
b=20
a,b=b,a
print("a value is",a)
a value is 20
print("b value is",b)
b value is 10
a=10
>>> b=20
>>> a=a+b
>>> b=a-b
>>> a=a-b
>>> print(a)
20
>>> print(b)
10
>>> a=20
>>> b=10
>>> a=a+b
>>> temp=a
>>> a=b
>>> temp=b
>>> print(a)
10
>>> print(b)
10
>>> b=temp
>>> print(b)
10
>>> b=b+a
>>> print(b)
20
>>> print(a)
10
