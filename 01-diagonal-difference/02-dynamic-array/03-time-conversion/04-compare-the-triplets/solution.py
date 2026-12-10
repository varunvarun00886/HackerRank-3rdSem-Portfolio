#!/bin/python3

import os


def compareTriplets(a, b):
    alice_score = 0
    bob_score = 0

    for alice_rating, bob_rating in zip(a, b):
        if alice_rating > bob_rating:
            alice_score += 1
        elif bob_rating > alice_rating:
            bob_score += 1

    return [alice_score, bob_score]


if __name__ == '__main__':
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    result = compareTriplets(a, b)

    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        fptr.write(' '.join(map(str, result)) + '\n')
