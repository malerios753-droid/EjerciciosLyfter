class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_back(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def print_all(self):
        if self.head is None:
            print("Empty list")
            return

        current = self.head
        output = ""
        while current is not None:
            output += str(current.data)
            if current.next is not None:
                output += " -> "
            current = current.next
        print(output)

    def bubble_sort(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            current = self.head


            while current.next is not None:
                if current.data > current.next.data:
                    temp_data = current.data
                    current.data = current.next.data
                    current.next.data = temp_data
                    swapped = True

                current = current.next 


if __name__ == "__main__":
    print("=== PRUEBA BUBBLE SORT EN LINKED LIST ===")
    ll = LinkedList()
    ll.insert_back(40)
    ll.insert_back(10)
    ll.insert_back(30)
    ll.insert_back(20)
    ll.insert_back(-5)

    print("Original:")
    ll.print_all()

    ll.bubble_sort()
    print("Ordenada:")
    ll.print_all()


    print("\n--- Casos límite ---")
    empty_ll = LinkedList()
    empty_ll.bubble_sort()
    empty_ll.print_all()

    single_ll = LinkedList()
    single_ll.insert_back(99)
    single_ll.bubble_sort()
    single_ll.print_all()





