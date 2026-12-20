cnf = [{1, 2}, {-1, 3}, {-2, 3}, {-3}]

# Каждый шаг: (номер первого родителя, номер второго родителя, резольвента).
steps = [
    (3, 4, {-2}),
    (2, 4, {-1}),
    (1, 6, {2}),
    (5, 7, set()),
]

wrong_steps = steps.copy()
wrong_steps[2] = (1, 6, {1})


def check(cnf, steps):
    clauses = list(cnf)
    valid = [True] * len(clauses)

    for first, second, result in steps:
        left, right = clauses[first - 1], clauses[second - 1]

        correct = valid[first - 1] and valid[second - 1] and any(-x in right and (left - {x}) | (right - {-x}) == result for x in left)

        clauses.append(result)
        valid.append(correct)
        print(f"Шаг {len(clauses)}:", "верно" if correct else "неверно")

    if steps and all(valid) and clauses[-1] == set():
        print("Вывод верен: получен пустой дизъюнкт")
    else:
        print("Вывод неверен")

check(cnf, steps)
check(cnf, wrong_steps)