"""
    Implement lower bound binary search
"""
import medications as m
from datetime import datetime

def binary_search(medications,target_time):
    """
        Lowest bound binary search to find the first index of 
        the next medication given the current time. 
        i.e. If the time is 6AM, then print Vitamin C because it is scheduled to be taken or 8AM

        @p: medications (list): imported from medications.py; list of medications
        @p: target_time (int): current time of reference in minutes from midnight
    """

    #1. Set left = 0.
    left = 0

    #2. Set right = len(medications).
    right = len(medications)

    #4. Compare the middle medication's time with the target time.
    #5. If the middle time is earlier than the target, search the right half.
    #6. Otherwise, search the left half.
    #7. Continue until left and right meet.
    while left < right:
        #3. Calculate the middle index.
        mid = (left+right)//2
        mid_med_time = m.convert_to_minutes(medications[mid]["time"])

        if mid_med_time < target_time:
            left = mid + 1
        else:
            right = mid
    
    return left

now = datetime.now()
target_time_str = now.strftime("%H:%M")
target_min = m.convert_to_minutes(target_time_str)

#print(binary_search(m.medications,target_min))

#print(binary_search(m.medications, m.convert_to_minutes("06:00")))
#print(binary_search(m.medications, m.convert_to_minutes("10:00")))
#print(binary_search(m.medications, m.convert_to_minutes("13:00")))

indx = binary_search(m.medications,m.convert_to_minutes("10:00"))
meds_lst=[]
if indx < len(m.medications):
    for i in range (indx,len(m.medications)):
        if m.convert_to_minutes(m.medications[indx]["time"]) == m.convert_to_minutes(m.medications[i]["time"]):
            meds_lst.append(m.medications[i])
        else:
            break

def get_next_medications(medications, target_time):
    """
        Binary search and collection logic.
        @p medications(list): list of medications inherited from medications.py
        @p target_time(int): time in min from midnight
    """
    #1. Set left = 0.
    left = 0

    #2. Set right = len(medications).
    right = len(medications)

    #4. Compare the middle medication's time with the target time.
    #5. If the middle time is earlier than the target, search the right half.
    #6. Otherwise, search the left half.
    #7. Continue until left and right meet.
    while left < right:
        #3. Calculate the middle index.
        mid = (left+right)//2
        mid_med_time = m.convert_to_minutes(medications[mid]["time"])

        if mid_med_time < target_time:
            left = mid + 1
        else:
            right = mid

    indx = left

    meds_lst=[]
    while ((not meds_lst) and (indx < len(medications))):
        for i in range (indx,len(medications)):
            #Time is different
            if (m.convert_to_minutes(medications[indx]["time"]) != m.convert_to_minutes(medications[i]["time"])):
                indx = i
                break
            #Medication is complete
            elif medications[i]["completed"]:
                continue
            else:
                meds_lst.append(medications[i])
        else:
            indx = len(medications)

            


    return  meds_lst

#print(get_next_medications(m.medications, m.convert_to_minutes("10:00")))   