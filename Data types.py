Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #data types
>>> a=4
>>> type(a)
<class 'int'>
>>> b=100
>>> type(b)
<class 'int'>
>>> c=8.9
>>> type(c)
<class 'float'>
>>> d="code"
>>> type(d)
<class 'str'>
>>> e="codegnan"
>>> type(e)
<class 'str'>
>>> f='''Python'''
>>> type(f)
<class 'str'>
>>> g="p"
>>> type(g)
<class 'str'>
>>> x=5+9j
>>> type(x)
<class 'complex'>
>>> y=3j+6
>>> type(y)
<class 'complex'>
>>> z=6j
>>> type(z)
<class 'complex'>
>>> a=6+3i
SyntaxError: invalid decimal literal
>>> b=j
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    b=j
NameError: name 'j' is not defined
b="j"
type(b)
<class 'str'>
a=True
type(a)
<class 'bool'>
b=False
type(b)
<class 'bool'>
a=true
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    a=true
NameError: name 'true' is not defined. Did you mean: 'True'?
a="true"
type(a)
<class 'str'>

$int
SyntaxError: invalid syntax
#int
int(7)
7
int(7.8)
7
int("harika")
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    int("harika")
ValueError: invalid literal for int() with base 10: 'harika'
int(7+9j)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    int(7+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
#float
float(3)
3.0
float(7.8)
7.8
float("hi")
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    float("hi")
ValueError: could not convert string to float: 'hi'
float(7+9j)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    float(7+9j)
TypeError: float() argument must be a string or a real number, not 'complex'

#str
str(7)
'7'
ste(8.9)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    ste(8.9)
NameError: name 'ste' is not defined. Did you mean: 'str'?
str(8.9)
'8.9'
ste("hello")
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    ste("hello")
NameError: name 'ste' is not defined. Did you mean: 'str'?
str("hello")
'hello'
str(6+9j)
'(6+9j)'
str(True)
'True'
str(False)
'False'

#complex
complex(2)
(2+0j)
complex(8+9j)
(8+9j)
complex("harika")
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    complex("harika")
ValueError: complex() arg is a malformed string
complex(True)
(1+0j)
complex(False)
0j
complex(8.9)
(8.9+0j)
