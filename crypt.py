print("Crypt-o-Script V1.0.0")
print()

com = input("Select Mode: [E]ncrypt or [D]ecrypt: ").upper()

if(com != 'E' and com != 'D'):
    print("Error - Invalid Command. You can only enter 'E' or 'D'")
    exit()
else:
    if com == 'E': print("Encrypt Mode selected, enter the text to be encrypted.")
    if com == 'D': print("Decrypt Mode selected, enter the text to be decrypted.")
print()

text = input("Enter the text: ")
pas = input("Enter the password: ")
h = 0

while h < len(pas):
    if pas[h].isdigit() == False:
        print("Error: Invalid Password. You can only enter a number.")
        exit()
    h += 1
out = ""
buf = 0
i = 0
p = 0

if com == 'E':

    while i < len(text):
        buf = ord(text[i]) + int(pas[p])
        if buf >= 127: buf -= 95
        out += chr(buf)
        p += 1; i += 1
        if p >= len(pas): p = 0

if com == 'D':
    buf = 0
    i = 0
    p = 0

    while i < len(text):
        buf = int(ord(text[i])) - int(pas[p])
        if buf <= 31: buf += 95
        out += chr(buf)
        p += 1; i += 1
        if p >= len(pas): p = 0

print()
print("Output Text: ")
print(out)
print()
print("Press ENTER to close")
input()
