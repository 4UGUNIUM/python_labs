import operator


def stack_push(st, item):
    st.append(item)


def stack_pop(st):
    if not st:
        raise IndexError("Стек пуст")
    return st.pop()


def stack_peek(st):
    return st[-1] if st else None


def stack_is_empty(st):
    return not st


def queue_enqueue(q, item):
    q.append(item)


def queue_dequeue(q):
    if not q:
        raise IndexError("Очередь пуста")
    return q.popleft()


def queue_peek(q):
    return q[0] if q else None


def queue_is_empty(q):
    return not q


def is_balanced(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in s:
        if char in "([{":
            stack_push(stack, char)
        elif char in pairs:
            if stack_is_empty(stack) or stack_pop(stack) != pairs[char]:
                return False
    return stack_is_empty(stack)


def rpn(expr: str) -> float:
    """Вычисляет выражение с операциями +, -, * и /."""
    operations = {"+": operator.add, "-": operator.sub,
                  "*": operator.mul, "/": operator.truediv}
    stack = []
    for token in expr.split():
        if token in operations:
            if len(stack) < 2:
                raise ValueError(f"Недостаточно операндов для {token!r}")
            right = stack_pop(stack)
            left = stack_pop(stack)
            stack_push(stack, operations[token](left, right))
        else:
            try:
                value = float(token)
            except ValueError as error:
                raise ValueError(f"Неизвестный токен: {token!r}") from error
            stack_push(stack, value)
    if len(stack) != 1:
        raise ValueError("Выражение должно дать ровно один результат")
    return stack_pop(stack)
