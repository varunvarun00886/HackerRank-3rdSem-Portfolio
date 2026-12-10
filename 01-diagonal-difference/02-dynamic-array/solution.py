#!/bin/python3

import os


def dynamicArray(n, queries):
    sequences = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for query_type, x, y in queries:
        index = (x ^ last_answer) % n
        sequence = sequences[index]

        if query_type == 1:
            sequence.append(y)
        else:
            last_answer = sequence[y % len(sequence)]
            answers.append(last_answer)

    return answers


if __name__ == '__main__':
    n, q = map(int, input().split())

    queries = []
    for _ in range(q):
        queries.append(list(map(int, input().split())))

    result = dynamicArray(n, queries)

    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        for answer in result:
            fptr.write(f'{answer}\n')
