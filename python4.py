name = "yogesh"

lenght = len(name)
print(lenght)

nameshort = name[0:3]
nameshort1 = name[0:4]
nameshort2 = name[2:6]
nameshort3 = name[0:]
nameshort4 = name[:5]
nameshort5 = name[-5:-2]

print(nameshort)
print(nameshort1)
print(nameshort2)
print(nameshort3)
print(nameshort4)
print(nameshort5)

# 2nd method to print the substring

print(name[0:3])
print(name[0:4])
print(name[2:6])
print(name[0:])
print(name[:3])
print(name[:])
print(name[-4:-1])

# skip concepts of a string

a = "123456789"
print(a[1:7:3])  # out=25 idx1 to idx7=1234567  1idx=2 and after 2 jumps 4th idx val=5

# functions of string
name = "yogesh"
print(len(name))  # len=6

print(name.endswith("sh"))    # True
print(name.endswith("shaa"))  # False
print(name.startswith("Yo"))  # False
print(name.startswith("yo"))  # True
print(name.capitalize())      # Yogesh

# Create a sample string
s = "  Hello World 123  "
t = "python"

# 1. Changing case
print(s.upper())       # "  HELLO WORLD 123  "
print(s.lower())       # "  hello world 123  "
print(s.title())       # "  Hello World 123  "
print(s.capitalize())  # "  Hello world 123  "
print(s.swapcase())    # "  hELLO wORLD 123  "

# 2. Removing spaces
print(s.strip())       # "Hello World 123"
print(s.lstrip())      # "Hello World 123  "
print(s.rstrip())      # "  Hello World 123"

# 3. Searching
print(s.find("World"))   # 8
print(s.rfind("l"))      # 11
print(s.index("World"))  # 8
# print(s.index("XYZ"))  # ValueError if not found
print(s.count("l"))      # 3

# 4. Checking start/end
print(s.startswith("  He"))  # True
print(s.endswith("123  "))   # True

# 5. Splitting & Joining
print(s.split())          # ['Hello', 'World', '123']
print(s.split("o"))       # ['  Hell', ' W', 'rld 123  ']
print(".".join(["a", "b", "c"]))  # "a.b.c"

# 6. Replace
print(s.replace("World", "Python"))  # "  Hello Python 123  "

# 7. Alignment
print(t.center(10, "-"))   # "--python--"
print(t.ljust(10, "*"))    # "python****"
print(t.rjust(10, "*"))    # "****python"
print("42".zfill(5))       # "00042"

# 8. Checks (boolean)
print("hello".isalpha())   # True
print("12345".isdigit())   # True
print("abc123".isalnum())  # True
print("   ".isspace())     # True
print("Hello".istitle())   # True
print("hello".islower())   # True
print("HELLO".isupper())   # True

# 9. Encoding & Formatting
print("hello".encode())    # b'hello'
print("{:>10}".format("hi"))   # "        hi"
print("{:.3}".format("Python")) # "Pyt"