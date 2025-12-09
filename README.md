# Лабораторная работа 2

Дисциплина: Искусственный интеллект  
Тема: Минимакс с альфа-бета отсечением  

## Вариант 5

- Глубина дерева: 7  
- Ширина дерева: 2  
- Особенность: часть листьев имеет одинаковые значения, чтобы проверить работу алгоритма на равных путях.

## Цель работы

Научиться реализовывать оптимизированный алгоритм минимакс с альфа-бета отсечением для глубоких игровых деревьев, а также сравнить эффективность обычного минимакса и оптимизированного варианта.

## Теоретическая часть

Алгоритм минимакс используют для поиска оптимальной стратегии в играх с двумя игроками (MAX и MIN).  
- Игрок MAX стремится максимизировать итоговое значение.  
- Игрок MIN стремится минимизировать итоговое значение.  

Алгоритм строит дерево возможных состояний и оценивает его от листьев к корню.

Недостаток стандартного минимакса - экспоненциальный рост числа узлов.  
Чтобы ускорить работу, используют альфа-бета отсечение. Оно позволяет не рассматривать ветви, которые уже не могут повлиять на итоговый результат.

- alpha (альфа) - максимальное значение, которое MAX гарантированно может получить на текущем пути;  
- beta (бета) - минимальное значение, которое MIN гарантированно может получить на текущем пути.  

Если в процессе обхода дерева получается, что дальнейший просмотр поддерева не может изменить итоговое значение (beta <= alpha), то эту ветвь можно отсечь и не рассматривать дальше.

## Реализация

В программе реализованы две функции:

- `minimax` - классический алгоритм минимакс;  
- `alpha_beta` - минимакс с альфа-бета отсечением.  

Также считаются:

- количество просмотренных узлов для каждого алгоритма;  
- время выполнения (в миллисекундах);  
- значения, которые возвращают оба варианта алгоритма, чтобы проверить корректность.

Ниже приведен полный код программы.

```csharp
import math
import random
import time


nodes_checked_minimax = 0
nodes_checked_alpha_beta = 0


def minimax(depth, max_depth, is_max, values, pos, branching_factor):
    """
    Алгоритм минимакс без отсечения.
    depth        - текущая глубина
    max_depth    - максимальная глубина дерева
    is_max       - ходит ли сейчас MAX
    values       - список значений листьев
    pos          - индекс текущего узла в уровне (0..b^depth - 1)
    branching_factor - ширина дерева
    """
    global nodes_checked_minimax
    nodes_checked_minimax += 1

  
    if depth == max_depth:
        return values[pos]

    if is_max:
        best = -math.inf
        for i in range(branching_factor):
            child_pos = pos * branching_factor + i
            val = minimax(
                depth + 1,
                max_depth,
                False,
                values,
                child_pos,
                branching_factor,
            )
            best = max(best, val)
        return best
    else:
        best = math.inf
        for i in range(branching_factor):
            child_pos = pos * branching_factor + i
            val = minimax(
                depth + 1,
                max_depth,
                True,
                values,
                child_pos,
                branching_factor,
            )
            best = min(best, val)
        return best


def alpha_beta(depth, max_depth, is_max, values, pos, branching_factor, alpha, beta):
    """
    Алгоритм минимакс с альфа-бета отсечением.
    Параметры те же, плюс alpha и beta.
    """
    global nodes_checked_alpha_beta
    nodes_checked_alpha_beta += 1


    if depth == max_depth:
        return values[pos]

    if is_max:
        best = -math.inf
        for i in range(branching_factor):
            child_pos = pos * branching_factor + i
            val = alpha_beta(
                depth + 1,
                max_depth,
                False,
                values,
                child_pos,
                branching_factor,
                alpha,
                beta,
            )
            best = max(best, val)
            alpha = max(alpha, best)
            
            if beta <= alpha:
                break
        return best
    else:
        best = math.inf
        for i in range(branching_factor):
            child_pos = pos * branching_factor + i
            val = alpha_beta(
                depth + 1,
                max_depth,
                True,
                values,
                child_pos,
                branching_factor,
                alpha,
                beta,
            )
            best = min(best, val)
            beta = min(beta, best)
           
            if beta <= alpha:
                break
        return best


def main():
    global nodes_checked_minimax, nodes_checked_alpha_beta

    depth = 7
    branching_factor = 2
    leaf_count = branching_factor ** depth


    leaf_values = []
    for i in range(leaf_count):
        if i % 5 == 0:
            leaf_values.append(7)     
        elif i % 3 == 0:
            leaf_values.append(-2)
        else:
            leaf_values.append(random.randint(-10, 10))


    nodes_checked_minimax = 0
    nodes_checked_alpha_beta = 0


    start1 = time.time()
    minimax_value = minimax(0, depth, True, leaf_values, 0, branching_factor)
    end1 = time.time()

  
    start2 = time.time()
    alpha_beta_value = alpha_beta(
        0,
        depth,
        True,
        leaf_values,
        0,
        branching_factor,
        -math.inf,
        math.inf,
    )
    end2 = time.time()

    print("===== Результаты =====")
    print(f"Minimax value: {minimax_value}")
    print(f"Alpha-Beta value: {alpha_beta_value}")
    print(f"Minimax nodes checked: {nodes_checked_minimax}")
    print(f"Alpha-Beta nodes checked: {nodes_checked_alpha_beta}")
    print(f"Minimax time (ms): {(end1 - start1) * 1000:.2f}")
    print(f"Alpha-Beta time (ms): {(end2 - start2) * 1000:.2f}")


if __name__ == "__main__":
    main()
```

## Пример результата работы программы

При запуске программы формируется массив листьев с повторами и выполняется два запуска алгоритма: классический минимакс и минимакс с альфа-бета отсечением.  

На экран выводятся:

- значение, найденное алгоритмом минимакс;  
- значение, найденное алгоритмом с альфа-бета отсечением;  
- количество просмотренных узлов для каждого варианта;  
- время работы каждого алгоритма в миллисекундах.  

Конкретные числа могут отличаться при каждом запуске из-за использования случайных значений для листьев, но значения `Minimax value` и `Alpha-Beta value` должны совпадать.

## Выводы

В ходе выполнения лабораторной работы был реализован алгоритм минимакс и его оптимизированный вариант с альфа-бета отсечением для дерева глубиной 7.  
Были добавлены повторяющиеся значения листьев, что позволило проверить обработку равных путей.

Эксперименты показали, что альфа-бета отсечение заметно сокращает количество проверяемых узлов и время выполнения, при этом результат остается тем же.  
Это подтверждает эффективность оптимизации при работе с глубокими игровыми деревьями.

![alt text](image.png)
