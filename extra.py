vowels = ["a","e","i","o","u"]
digits = ['0','1','2','3','4','5','6','7','8','9']

v = 0
c = 0
d = 0
s = 0

string = input("Enter a combination od ONLY lettres, numbers and spaces:")

for char in string:
    if char in vowels:
        v += 1

    elif char == " ":
        s += 1

    elif char in digits:
        d += 1

    else:
        c += 1

print("Vowels :",v)
print("Consonants :",c)
print("Digits :",d)
print("Spaces :",s)