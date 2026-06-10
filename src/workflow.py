from graph import Graph
from max_heap import MaxHeap

class WorkflowEngine:
    def process(self, tasks, dependencies):
        graph = Graph()

        for task in tasks:
            graph.add_vertex(task["id"])

        for dep in dependencies:
            graph.add_edge(dep[0], dep[1])

        if graph.has_cycle():
            return {
                "cycle_detected": True,
                "execution_order": []
            }

        topo = graph.topological_sort()

        priorities = {t["id"]: t["priority"] for t in tasks}
        heap = MaxHeap()

        for task_id in topo:
            heap.insert((priorities[task_id], task_id))

        order = []
        while True:
            item = heap.extract_max()
            if item is None:
                break
            order.append(item[1])

        return {
            "cycle_detected": False,
            "execution_order": order
        }