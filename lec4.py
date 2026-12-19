# dictionary
info={
    "name":"apnacollege",
    "subject": ["python","C","Java"],
    "topics":("dict","set"),
    "age": 35,
    "is_adult": True,
    12.44 : 94.4
}
# print(type(info))
# print(info["topics"])
# info["topics"]=("hi","no")
# print(info)
# info["guitar"]= "music"
# print (info)
# null_dict={}
# print(null_dict)
# null_dict["name"]="Dikshya"
# print(null_dict)
student = {
    "name":"Dikshya",
    "Subjects": {
        "phy":45,
        "chem":89,
        "comp":45
    }
}
# print(student["Subjects"]["chem"])
# print(len(list(student.keys())))
# print(len(student))
# print(len(list(student.values())))
# pairs=list(student.items())
# print(pairs[0])
# print(student["name1"]) #error dekhauxa yespaxi ko code run nai hudaina
# print(student.get("name1")) #none pass garxa
student.update ({"city":"kathmandu","age":21})
print(student)