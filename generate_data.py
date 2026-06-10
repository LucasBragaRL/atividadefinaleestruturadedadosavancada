import json
import random

tasks = []
deps = []

for i in range(10000):
    tasks.append({
        "id": f"T{i}",
        "priority": random.randint(1,100)
    })

for _ in range(25000):
    a = random.randint(0,9998)
    b = random.randint(a+1,9999)
    deps.append([f"T{a}", f"T{b}"])

with open("data/input_estresse.json","w") as f:
    json.dump({"tasks": tasks, "dependencies": deps}, f)