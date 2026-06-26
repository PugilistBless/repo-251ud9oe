"""Comprehensive tests for the data_structures module."""

import pytest

from src.data_structures import LinkedList, Queue, Stack


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Pop from empty stack"):
            s.pop()

    def test_peek(self):
        s = Stack()
        s.push("hello")
        assert s.peek() == "hello"
        assert s.size() == 1  # peek doesn't remove

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Peek from empty stack"):
            s.peek()

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(42)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push("a")
        s.push("b")
        assert s.size() == 2
        s.pop()
        assert s.size() == 1

    def test_push_various_types(self):
        s = Stack()
        s.push(None)
        s.push([1, 2, 3])
        s.push({"key": "value"})
        assert s.pop() == {"key": "value"}
        assert s.pop() == [1, 2, 3]
        assert s.pop() is None


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Dequeue from empty queue"):
            q.dequeue()

    def test_front(self):
        q = Queue()
        q.enqueue("first")
        q.enqueue("second")
        assert q.front() == "first"
        assert q.size() == 2  # front doesn't remove

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Front from empty queue"):
            q.front()

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue("x")
        q.enqueue("y")
        assert q.size() == 2
        q.dequeue()
        assert q.size() == 1

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        for i in range(5):
            assert q.dequeue() == i


class TestLinkedList:
    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        ll.prepend(3)
        assert ll.to_list() == [3, 2, 1]

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(1) is True
        assert ll.to_list() == [2, 3]

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(3) is True
        assert ll.to_list() == [1, 2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.delete(99) is False

    def test_delete_from_empty(self):
        ll = LinkedList()
        assert ll.delete(1) is False

    def test_find(self):
        ll = LinkedList()
        ll.append("a")
        ll.append("b")
        ll.append("c")
        assert ll.find("b") is True
        assert ll.find("z") is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.delete(1)
        assert ll.size() == 1

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_to_list_empty(self):
        ll = LinkedList()
        assert ll.to_list() == []

    def test_mixed_operations(self):
        ll = LinkedList()
        ll.append(1)
        ll.prepend(0)
        ll.append(2)
        ll.prepend(-1)
        assert ll.to_list() == [-1, 0, 1, 2]
        assert ll.size() == 4
        ll.delete(0)
        assert ll.to_list() == [-1, 1, 2]
