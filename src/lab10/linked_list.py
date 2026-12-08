class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def ll_from_list(values):
    head = None
    for value in reversed(values):
        head = ll_prepend(head, value)
    return head


def ll_to_list(head):
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def ll_length(head):
    length = 0
    while head is not None:
        length += 1
        head = head.next
    return length


def ll_prepend(head, value):
    return Node(value, head)


def ll_append(head, value):
    if head is None:
        return Node(value)
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = Node(value)
    return head


def ll_insert(head, idx: int, value):
    if type(idx) is not int:
        raise TypeError("Индекс должен быть целым числом")
    if idx < 0:
        raise IndexError("Индекс вставки вне списка")
    if idx == 0:
        return ll_prepend(head, value)
    previous = head
    for _ in range(idx - 1):
        if previous is None:
            raise IndexError("Индекс вставки вне списка")
        previous = previous.next
    if previous is None:
        raise IndexError("Индекс вставки вне списка")
    previous.next = Node(value, previous.next)
    return head


def ll_remove(head, value):
    previous = None
    current = head
    while current is not None:
        if current.value == value:
            if previous is None:
                return current.next
            previous.next = current.next
            return head
        previous, current = current, current.next
    raise ValueError(f"Значение {value!r} не найдено")


def ll_reverse(head):
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous


def ll_repr(head):
    return " -> ".join([f"[{value}]" for value in ll_to_list(head)] + ["None"])


def ll_middle(head):
    """На чётной длине возвращает второй из двух средних узлов."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def ll_has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


class DoublyNode:
    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next


def dll_from_list(values):
    head = tail = None
    for value in values:
        node = DoublyNode(value, prev=tail)
        if tail is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def dll_append(head, value):
    if head is None:
        return DoublyNode(value)
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = DoublyNode(value, prev=tail)
    return head


def dll_repr(head):
    if head is None:
        return "None"
    parts = []
    while head is not None:
        parts.append(f"[{head.value}]")
        head = head.next
    return "None <- " + " <-> ".join(parts) + " -> None"
