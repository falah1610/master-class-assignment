
from functools import reduce
from itertools import groupby
import json
import csv

users = [
    {"id": 1, "name": "Shwethaa", "active": True, "age": 21, "country": "IN", "spent": 500},
    {"id": 2, "name": "Dhurbo", "active": True, "age": 24, "country": "UK", "spent": 400},
    {"id": 3, "name": "Rajmohan", "active": True, "age": 21, "country": "IN", "spent": 900},
    {"id": 4, "name": "Harshit", "active": False, "age": 20, "country": "US", "spent": 800},
    {"id": 5, "name": "Hem", "active": True, "age": 23, "country": "IN", "spent": 501},
]

#  map
names = list(map(lambda u: u["name"], users))
# Output:
# ['Shwethaa', 'Dhurbo', 'Rajmohan', 'Harshit', 'Hem']

# filter 
active_users = list(filter(lambda u: u["active"], users))
# Output:
# ['Shwethaa', 'Dhurbo', 'Rajmohan', 'Hem']

# reduce 
total_spent = reduce(lambda acc, u: acc + u["spent"], users, 0)
# Output:
# 3101


# List comprehension 
indian_users = [u for u in users if u["country"] == "IN"]
# Output (names):
# ['Shwethaa', 'Rajmohan', 'Hem']

# Dict comprehension 
id_name_map = {u["id"]: u["name"] for u in users}
# Output:
# {1: 'Shwethaa', 2: 'Dhurbo', 3: 'Rajmohan', 4: 'Harshit', 5: 'Hem'}

# Nested comprehension 
# extract all characters from all names
all_chars = [ch for u in users for ch in u["name"]]
# Output example:
# ['S','h','w','e','t','h','a','a','D','h','u','r','b','o','R', ...]


# Sorting 
sorted_by_spent = sorted(users, key=lambda u: u["spent"], reverse=True)
# Output:
# [('Rajmohan', 900), ('Harshit', 800), ('Hem', 501), ('Shwethaa', 500), ('Dhurbo', 400)]

#  Pipeline style (filter + sort)
pipeline = (
    sorted(
        filter(lambda u: u["active"], users),
        key=lambda u: u["age"]
    )
)
# Output (name, age):
# [('Shwethaa', 21), ('Rajmohan', 21), ('Hem', 23), ('Dhurbo', 24)]

# Grouping 
users_sorted_country = sorted(users, key=lambda u: u["country"])
grouped_by_country = {
    country: list(group)
    for country, group in groupby(users_sorted_country, key=lambda u: u["country"])
}
# Output (country -> names):
# {
#   'IN': ['Shwethaa', 'Rajmohan', 'Hem'],
#   'UK': ['Dhurbo'],
#   'US': ['Harshit']
# }

# File I/O
# TXT
with open("summary.txt", "w") as f:
    f.write("User Summary\n")
    f.write(f"Total Users: {len(users)}\n")
    f.write(f"Active Users: {len(active_users)}\n")
    f.write(f"Total Spent: {total_spent}\n")

# JSON
with open("users.json", "w") as f:
    json.dump(users, f, indent=4)

# CSV 
with open("users.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=users[0].keys())
    writer.writeheader()
    writer.writerows(users)
