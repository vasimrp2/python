# dict = Dictionary in python
# it is an unordered collection of key-value pairs within {}
# it is mutable means we can change value inside it.

# a = {'id':101, 'name':'Vasim','age':34}
# print(f"ID: {a['id']}")
# print(f"Name : {a['name']}")
# print(f"Age : {a['age']}")
# print(f"Type of a : {type(a)}")
# a['name'] = "Vasim Pathan"
# print(f"Updated list : {a}")

# # GET keys only
# print(f"Extracting Keys : {a.keys()}")

# # Get values only
# print(f"Value of a: {a.values()}")

# #Adding value
# a['mobileno'] = "9156661693"
# print(a)

# #Update/append one dict to another
# d = {'department':'IT','post':'SW'}
# a.update(d)
# print(a)

# #To remove
# a.pop('post')
# print(a)

data = {
    "id":"143",
    "name":"Vasim Pathan",
    "gender":"Male",
    "age":"36",
    "dob":"03-03-1990"
}

data['age'] = '35'
data.update({"email":"vasimrp2@gmail.com"})
data.update({"child": ["Alishan", "Hasan"]}) # to add 
data.pop("email") # to remove the key and value

# Get all keys from dict
for x in data.keys():
    print(x)

# Get all values from dict
for v in data.values():
    print(v)

# Get key and value 
for key,value in data.items():
    print(key,":",value)
