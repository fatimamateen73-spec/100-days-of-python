from os import confstr


a= "alice"
print(len(a))
print(a.upper())
print(a.lower())
print(a.strip())
st1= "alice !!!"
rstrip= st1.rstrip("!")
print(st1.replace("alice", "bob"))
print(st1.startswith("alice"))
print(st1.endswith("!!!"))
st2= "alice, bob, charlie"
print(st2.split(","))
print(st2.split())
print(st2.find("bob"))
print(st2.capitalize())
print(st2.title())
str3="welcome to coonsole"
print(str3.center(50))
confstr= str3.count("o")
print(confstr)
print(st1.endswith("!!!"))
print(str3.isalnum())
print(str3.isalpha())