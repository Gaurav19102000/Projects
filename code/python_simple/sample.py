customers = [
    {"id": 1, "name": "Rahul", "age": 25, "city": "Delhi", "purchase": 5000},
    {"id": 2, "name": "Amit", "age": 30, "city": "Mumbai", "purchase": 7000},
    {"id": 3, "name": None, "age": 28, "city": "Delhi", "purchase": 3000},
    {"id": 4, "name": "Priya", "age": None, "city": "Pune", "purchase": 6000},
    {"id": 2, "name": "Amit", "age": 30, "city": "Mumbai", "purchase": 7000},
    {"id": 5, "name": "Karan", "age": 27, "city": "Delhi", "purchase": -100}
]

# Remove duplicate records
unique_customers = []

seen_id = []

for customers in customers:
    if customers['id'] not in seen_id:
        unique_customers.append(customers['id'])
        seen_id.append(customers['id'])

print(unique_customers)

# handling missing values

cleaned_customers = []

for customer in customers:
    if customer['name']== None:
        continue
    if customer['age']==None:
        customer['age']=0
    
    cleaned_customers.append(customer)


    
