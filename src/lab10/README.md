# Лабораторная работа №10 — структуры данных

| Структура | Порядок работы | Сложность |
|---|---|---|
| Стек на list | Последний добавленный элемент извлекается первым (LIFO) | Добавление и снятие с конца амортизированно O(1), просмотр O(1) |
| Очередь на deque | Первый добавленный элемент извлекается первым (FIFO) | Добавление, снятие слева и просмотр первого элемента O(1) |
| Односвязный список | Каждый узел хранит значение и ссылку на следующий узел | Вставка в начало O(1), поиск позиции или значения O(n) |

## Стек и очередь

Запуск интерпретатора из корня репозитория.

```powershell
python -i -m src.lab10.structures
```

```python
from collections import deque

st = []
stack_push(st, 1)
stack_push(st, 2)
print(stack_peek(st), stack_pop(st), stack_is_empty(st))  # 2 2 False

q = deque()
queue_enqueue(q, "A")
queue_enqueue(q, "B")
print(queue_peek(q), queue_dequeue(q), queue_is_empty(q))  # A A False

print(is_balanced("x[([]{})]"))  # True
print(is_balanced("([)]"))       # False
```

Для пустых структур просмотр возвращает `None`, а извлечение вызывает `IndexError`. Если `None` хранится как элемент, пустоту можно отдельно проверить через `stack_is_empty` или `queue_is_empty`. Проверка скобок обходит строку один раз, игнорирует прочие символы и использует стек открывающих скобок. Время O(n), дополнительная память O(n) в худшем случае.

## Односвязный список

`ll_from_list` собирает узлы, `ll_to_list` извлекает значения, `ll_length` считает узлы, а `ll_repr` отображает цепочку. Эти функции обходят данные за O(n). Пустой список представлен значением `None`.

`ll_prepend`, `ll_append` и `ll_insert` возвращают голову списка после вставки. `ll_remove` удаляет первое совпадение и вызывает `ValueError`, если значения нет. Индекс вставки может быть от нуля до длины включительно, за пределами диапазона возникает `IndexError`. Разворот меняет ссылки существующих узлов за O(n) и использует O(1) дополнительной памяти.

```python
from src.lab10.linked_list import (
    ll_from_list, ll_to_list, ll_length, ll_prepend, ll_append,
    ll_insert, ll_remove, ll_reverse, ll_repr,
)

head = ll_from_list([1, 2, 3])
print(ll_repr(head))  # [1] -> [2] -> [3] -> None
head = ll_reverse(head)
print(ll_repr(head))  # [3] -> [2] -> [1] -> None
head = ll_prepend(head, 4)
head = ll_append(head, 0)
head = ll_insert(head, 1, 9)
head = ll_remove(head, 2)
print(ll_to_list(head), ll_length(head))  # [4, 9, 3, 1, 0] 5
```

![Вывод запуска стека, очереди, проверки скобок и разворота списка](../../images/lab10/structures.png)

## Бенчмарк

```powershell
python -m src.lab10.bench
```

`timeit` измеряет время всей серии из 10 000 или 100 000 операций. Для очереди исходные контейнеры заполнены до замера. Для вставок оба контейнера изначально пусты. В таблице и [bench.csv](../../data/lab10/bench.csv) коэффициент равен времени list, делённому на время deque или связного списка.

![Фактические замеры времени в консоли](../../images/lab10/bench.png)

При `list.pop(0)` оставшиеся элементы каждый раз сдвигаются. Пока очередь опустошается, суммарное число сдвигов растёт как O(n²). `deque.popleft()` снимает первый элемент за O(1), поэтому серия из n снятий обходится в O(n).

`ll_prepend` создаёт узел и связывает его с прежней головой за O(1) независимо от длины списка. `list.insert(0, x)` сдвигает все уже накопленные элементы. Поэтому серия вставок занимает O(n) для узлов и O(n²) для обычного списка.

## Задание со звёздочкой

`ll_middle` находит середину двумя указателями и для чётной длины возвращает второй из средних узлов. `ll_has_cycle` определяет цикл алгоритмом Флойда. Обе функции используют O(1) дополнительной памяти. `dll_from_list` связывает узлы в обе стороны, `dll_append` добавляет узел в конец, а `dll_repr` показывает обе ссылки. `rpn` вычисляет выражения с операциями `+`, `-`, `*` и `/` на стеке.

```python
from src.lab10.linked_list import ll_middle, ll_has_cycle, dll_from_list, dll_append, dll_repr
from src.lab10.structures import rpn

print(ll_middle(head).value, ll_has_cycle(head))  # 3 False
chain = dll_append(dll_from_list(["A", "B"]), "C")
print(dll_repr(chain))  # None <- [A] <-> [B] <-> [C] -> None
print(rpn("3 4 + 2 *"))  # 14.0
```
