employees = [
    {
        "name": "Amit",
        "age": 28,
        "salary": 60000,
        "performance": {"rating": 4.5, "years": 3}
    },
    {
        "name": "Neha",
        "age": 22,
        "salary": 48000,
        "performance": {"rating": 3.2, "years": 1}
    },
    {
        "name": "Rohit",
        "age": 35,
        "salary": 80000,
        "performance": {"rating": 4.8, "years": 7}
    }
]


def evaluate_employee(employee: dict) -> dict:
    bonus = 0
    status = ""
    if employee["salary"] >= 70000:
        if employee["performance"]["rating"] >= 4.5:
            status = "Senior Eligible"
            bonus = employee["salary"] * 0.2
        else:
            status = "Senior Review"
            bonus = employee["salary"] * 0.1
    
    else:
        if employee["performance"]["years"] >= 2:
            status = "Mid Eligible"
            bonus = employee["salary"] * 0.1
        else:
            status = "Not Eligible"
            bonus = 0
    
    evaluated_employee = {
        "name" : employee["name"],
        "status" : status,
        "bonus" : bonus
    }

    return evaluated_employee

for employee in employees:
    evaluated_employee = evaluate_employee(employee)
    print(evaluated_employee)