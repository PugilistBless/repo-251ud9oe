"""Custom data structure implementations."""

from typing import Any


class Stack:
    """A LIFO (Last In, First Out) stack implementation."""

    def __init__(self):
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    """A FIFO (First In, First Out) queue implementation."""

    def __init__(self):
        self._items: list[Any] = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Front from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)


class LinkedList:
    """A singly linked list implementation."""

    class Node:
        def __init__(self, data: Any):
            self.data = data
            self.next: "LinkedList.Node | None" = None

    def __init__(self):
        self._head: "LinkedList.Node | None" = None
        self._size: int = 0

    def append(self, data: Any) -> None:
        """Add an element to the end of the list."""
        new_node = self.Node(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data: Any) -> None:
        """Add an element to the beginning of the list."""
        new_node = self.Node(data)
        new_node.next = self._head
        self._head = new_node
        self._size += 1

    def delete(self, data: Any) -> bool:
        """Delete the first occurrence of data. Returns True if found."""
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        """Check if data exists in the list."""
        current = self._head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> list[Any]:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def size(self) -> int:
        """Return the number of elements in the list."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0
