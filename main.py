def get_age(age):
    return age

'''
02

def make_user(name, age):
    return {
        "name":name,
        "age":age
    }

def check_adult(age):
    if age>=18:
        return True
    else:
        return False
    
def summarize_user(name, age):
    return {
        "name":name,
        "age":age,
        "is_adult": check_adult(age)
    }

# print(summarize_user("Yashodhan", 22))

'''


'''
03

def square(n:int) -> int:
    return n*n

def make_user(name: str, age: int) -> dict :
    return {
        "name"  :   name,
        "age"   :   age
    }

def check_adult(age: int) -> bool :
    if age>= 18:
        return True
    else:
        return False
    
def summarize_user(name: str, age: int) -> dict :
    return {
        "name"  :   name,
        "age"   :   age,
        "is_adult"  :   check_adult(age)
    }

'''

'''
04

def get_names(names: list) -> list:
    result = []
    for name in names:
        result.append(name)

    return result

def get_adult_users(users: list) ->list:
    # adult_users = [user for user in users if user["age"]>=18]
    adult_users = []
    for user in users:
        if user["age"] >= 18:
            adult_users.append(user)
    return adult_users

'''

'''
05


async def hello():
    return "hello"

async def fetch_data():
    return "data"

async def get_data():
    result = await fetch_data()
    return result

'''


'''
Challenge 01


def is_adult(age: int) -> bool:
    if age>=18:
        return True
    else:
        return False

async def process_users(users: list) -> dict:
    processed_users_list = []
    count = 0
    for user in users:
        is_adult_bool = is_adult(user["age"])
        if is_adult_bool and user["active"] == True:
            count += 1
            processed_users_list.append(
                {
                    "name" : user["name"],
                    "age" : user["age"],
                    "is_adult" : is_adult_bool
                }
            )

    processed_users_dict = {
        "count" : count,
        "users" : processed_users_list
    }

    return processed_users_dict     

'''

'''
order = 
{
    "order_id": 101,
    "user": "Amit",
    "amount": 2500,
    "status": "completed"
}

'''

async def summarize_orders(orders: list) -> dict:
    processed_orders_list = []
    total_orders = 0
    total_amount = 0
    for order in orders:
        if order["amount"]>1000 and order["status"] == "completed":
            total_orders += 1
            total_amount += order["amount"]
            processed_orders_list.append(
                {
                    "order_id" : order["order_id"],
                    "user" : order["user"],
                    "amount" : order["amount"]
                }
            )
    
    processed_orders_dict = {
        "total_orders" : total_orders,
        "total_amount" : total_amount,
        "orders" : processed_orders_list
    }

    return processed_orders_dict