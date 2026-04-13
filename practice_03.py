'''
📌 Problem Statement: Student Marks Analyzer System

Write a Python program to manage and analyze student marks using basic programming concepts.

Requirements:
1. Create an empty list to store student names.
2. Using a while loop, allow the user to enter student names one by one. Stop when the user chooses to exit.
3. For each student:
        Use a for loop to input marks for 3 subjects.
        Store the marks in a dictionary with the student’s name as the key.
4. Define a function to calculate:
        Total marks
        Average marks
5. Based on the average marks, determine the result using if-else conditions:
        Average ≥ 75 → Distinction
        Average ≥ 50 and < 75 → Pass
        Average < 50 → Fail
6. Store the final result in a dictionary in the following format:
        {
        "Student_Name": {
            "total": value,
            "average": value,
            "result": "Distinction/Pass/Fail"
        }
        }
7. After processing all students, display the results in a clear and readable format.
'''

from dummy_data import records

# def calculate_total(marks:list) -> int :
#     total = sum(marks)
#     return total

# def calculate_average(total:int, marks:list) -> float:
#     average = total / len(marks)
#     return average

# def calculate_result(average:float) -> str :
#     if average>=75:
#         return 'Distinction'
#     elif average >=50:
#         return 'Pass'
#     else:
#         return 'Fail'

# students :list[str] = []

# while True:
#     name = input("Enter the name of the student or type 'exit': ")
#     if name.lower() == "exit":
#         break
#     students.append(name)


# records :dict[str, dict] = {}

# for student in students:
#     marks : list[int] = []
#     for i in range(3):
#         marks_per_subject = int(input(f'Enter marks for subject {i+1}: '))
#         marks.append(marks_per_subject)

#     total = calculate_total(marks)
#     average = calculate_average(total, marks)
#     result = calculate_result(average)

#     records[student] = {
#         'total':total,
#         'average':average,
#         'result':result
#     }

# print(records)

def get_average(n):
    # print(n[0])
    # print(n[1])
    return n[1]['average']


max_average:float = 0.0
topper_name:str = ""
pass_count:int = 0
fail_count:int = 0
distinction_count:int = 0

for student_name, record in records.items():
    if record['average']>= max_average:
        max_average = record['average']
        topper_name = student_name
    
    if record['result'] == 'Pass':
        pass_count += 1
    elif record['result'] == 'Distinction':
        distinction_count += 1
    else:
        fail_count += 1

sorted_students = sorted(
    records.items(),
    key=get_average,
    reverse=True
)
print(sorted_students)

# print(max_average)
# print(topper_name)
# print(f"Distinction count: {distinction_count}, Pass count: {pass_count}, Fail count: {fail_count}")

# print(records.items())