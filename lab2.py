import math
import random
import time

# Глобальные счетчики посещенных узлов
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

    # Если дошли до листа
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

    # Лист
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
            # отсечение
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
            # отсечение
            if beta <= alpha:
                break
        return best


def main():
    global nodes_checked_minimax, nodes_checked_alpha_beta

    depth = 7
    branching_factor = 2
    leaf_count = branching_factor ** depth

    # Генерация листьев с повторяющимися значениями
    leaf_values = []
    for i in range(leaf_count):
        if i % 5 == 0:
            leaf_values.append(7)      # повторяющееся значение
        elif i % 3 == 0:
            leaf_values.append(-2)
        else:
            leaf_values.append(random.randint(-10, 10))

    # Сброс счетчиков
    nodes_checked_minimax = 0
    nodes_checked_alpha_beta = 0

    # Запуск обычного минимакса
    start1 = time.time()
    minimax_value = minimax(0, depth, True, leaf_values, 0, branching_factor)
    end1 = time.time()

    # Запуск минимакса с альфа-бета отсечением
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
