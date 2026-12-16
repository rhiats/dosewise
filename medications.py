#medications = list of medications (dict)
#Medication Dictionary to store medications
medications = [
    {
        "id":1,
        "name":"Vitamin C",
        "time":"8:00",
        "completed":False
    },
    {
        "id":2,
        "name":"B12",
        "time":"12:00",
        "completed":False
    },
    {
        "id":3,
        "name":"Fish Oil",
        "time":"12:00",
        "completed":False
    }
]

#print name of the first medication in the medications list
#print(medications[0]["name"])
#print the scheduled time of the second medication
#print(medications[1]["time"])
#change Fish Oil's completion status from False to True
for med in medications:
    if med["name"]=='Fish Oil':
        med["completed"]=True

#print(medications[2])

#convert to minutes
def convert_to_minutes(time_str):
    """
        Function to convert str time to minutes from midnight (0:00)
        @p time_str(str): input str denoting time
        @r minutes(int): time as minutes from midnight
    """
    hr,minutes=time_str.split(":")
    return int(hr)*60 + int(minutes)

#print(convert_to_minutes("8:30"))

def mark_medication_completed(medications, medication_id):
    """
        Change the status of a mediction to completed.
        @p: medications (list): list of medications
        @p: medication_id (int): Identifies the medication
    """
    #1. Iterate through the medication list.
    #2. Find the medication whose id matches medication_id.
    #3. Change its completed value to True.
    #4. Leave every other medication unchanged.

    for med in medications:
        if med["id"]==medication_id:
            med["completed"]=True

def add_medication(medications, med_name, med_time):
    """
        Given the user inputs of med name and med time return an 
        updated medications list with the newly added medication

        @p medications (lst): list of medications as dicts
        @p med_name (str): user inputed med name
        @p med_time (str): user inputed time to take medication

        @r medications (lst): updated with the new medication
    """

    medications.append({
        "id":max((med["id"] for med in medications), default=0) + 1,
        "name":med_name,
        "time":med_time,
        "completed":False        
    })

    return medications

#Sort mediecations list elements by time
def sort_medications_by_time(medications):
    """
        Sort list of medications by time for binary search algorithm
        @p medications (list): List of medications as dict obj
        @r medications (list): sorted by time
    """
    medications.sort(key=lambda med: convert_to_minutes(med["time"]))
    return medications

#print(medications)

#print(add_medication(medications, "Iron", "2:00"))