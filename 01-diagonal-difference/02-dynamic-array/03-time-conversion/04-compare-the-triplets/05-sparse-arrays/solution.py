#!/bin/python3

import os


def matchingStrings(stringList, queries):
    frequencies = {}

    for word in stringList:
        frequencies[word] = frequencies.get(word, 0) + 1

    return [frequencies.get(query, 0) for query in queries]


if __name__ == '__main__':
    string_count = int(input().strip())
    string_list = [input() for _ in range(string_count)]

    query_count = int(input().strip())
    queries = [input() for _ in range(query_count)]

    result = matchingStrings(string_list, queries)

    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        for count in result:
            fptr.write(f'{count}\n')
