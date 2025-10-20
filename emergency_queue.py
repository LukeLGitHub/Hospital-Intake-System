class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency
    
    def __repr__(self):
        return f"{self.name} ({self.urgency})"



class MinHeap:
    def __init__(self):
        self.data = []
    
    def _get_parent_index(self, index):
        return (index - 1) // 2
    
    def _get_left_child_index(self, index):
        return 2 * index + 1
    
    def _get_right_child_index(self, index):
        return 2 * index + 2
    
    def heapify_up(self, index):
        while index > 0:
            parent_index = self._get_parent_index(index)
            if self.data[index].urgency < self.data[parent_index].urgency:
                self.data[index], self.data[parent_index] = self.data[parent_index], self.data[index]
                index = parent_index
            else:
                break
    
    def heapify_down(self, index):
        size = len(self.data)
        while True:
            left = self._get_left_child_index(index)
            right = self._get_right_child_index(index)
            smallest = index

            if left < size and self.data[left].urgency < self.data[smallest].urgency:
                smallest = left
            if right < size and self.data[right].urgency < self.data[smallest].urgnecy:
                smallest = right

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break
    
    def insert(self, patient):
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)
    
    def peek(self):
        if not self.data:
            print("No patients in queue.")
            return None
        return self.data[0]
    
    def remove_min(self):
        if not self.data:
            print("No patients to remove")
            return None
        
        self.data[0], self.data[-1] = self.data[-1], self.data[0]
        min_patient = self.data.pop()

        if self.data:
            self.heapify_down(0)

        return min_patient
    
    def print_heap(self):
        if not self.data:
            print("The queue is empty.")
            return
        
        print("Current Queue:")
        for patient in self.data:
            print(f"- {patient.name} ({patient.urgency})")

    



# Test your MinHeap class here including edge cases
if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))

    heap.print_heap()

    next_up = heap.peek()
    print(f"\nNext up : {next_up.name}, {next_up.urgency}")

    served = heap.remove_min()
    print(f"\nServed patient: {served.name}")
    heap.print_heap()