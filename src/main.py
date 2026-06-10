import json
import sys
from workflow import WorkflowEngine

if len(sys.argv) < 3:
    print("Uso: python main.py entrada.json saida.json")
    sys.exit(1)

with open(sys.argv[1], "r", encoding="utf-8") as f:
    data = json.load(f)

engine = WorkflowEngine()
result = engine.process(data["tasks"], data["dependencies"])

with open(sys.argv[2], "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)