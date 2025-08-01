#indentity operators(is and in)

a=5

if type(a) is int:
    print("a is an integer")
elif type(a)  is str:
    print("a is a string")
else:
    print("a is neither an integer nor a string")

    #IN operators

name="Treasure"  
sent="Treasure is very beautiful"

if name in sent:
    print("Name is present in the sentence")
else:
    print("Name is not present in the sentence")