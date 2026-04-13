employees = [
    {"name": "Amit", "age": 28, "salary": 60000},
    {"name": "Neha", "age": 22, "salary": 48000},
    {"name": "Rohit", "age": 35, "salary": 80000}
]


def evaluate_employee(employee: dict) -> dict:
    bonus = 0
    status = "Non Eligible"
    if employee["salary"] >= 50000 and employee["age"] >= 25:
        status = "Eligible"
        bonus = employee["salary"] * 0.1
    else:
        status = "Non Eligible"
    
    evaluated_employee = {
        "name" : employee["name"],
        "status" : status,
        "bonus" : bonus
    }

    return evaluated_employee

for employee in employees:
    evaluated_employee = evaluate_employee(employee)
    print(evaluated_employee)