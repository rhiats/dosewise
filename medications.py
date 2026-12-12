#medications = list of medications (dict)
#Medication Dictionary to store medications
medications = [
    {
        "name":"Vitamin C",
        "time":"8:00",
        "completed":False
    },
    {
        "name":"B12",
        "time":"12:00",
        "completed":False
    },
    {
        "name":"Fish Oil",
        "time":"12:00",
        "completed":False
    }
]

#print name of the first medication in the medications list
print(medications[0]["name"])
#print the scheduled time of the second medication
print(medications[1]["time"])
#change Fish Oil's completion status from False to True
for i in range(len(medications)):
    med = medications[i]
    if med["name"]=='Fish Oil':
        med["completed"]=True

print(medications[2])
