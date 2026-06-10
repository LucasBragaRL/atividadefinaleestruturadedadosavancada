class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, item):
        self.heap.append(item)
        self._up(len(self.heap)-1)

    def extract_max(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._down(0)
        return root

    def _up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.heap[idx][0] > self.heap[parent][0]:
                self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
                idx = parent
            else:
                break

    def _down(self, idx):
        n = len(self.heap)
        while True:
            largest = idx
            l = 2 * idx + 1
            r = 2 * idx + 2

            if l < n and self.heap[l][0] > self.heap[largest][0]:
                largest = l

            if r < n and self.heap[r][0] > self.heap[largest][0]:
                largest = r

            if largest != idx:
                self.heap[idx], self.heap[largest] = self.heap[largest], self.heap[idx]
                idx = largest
            else:
                break