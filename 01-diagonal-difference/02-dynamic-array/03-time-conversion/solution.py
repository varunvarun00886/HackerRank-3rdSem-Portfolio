#!/bin/python3

import os


def timeConversion(s):
    hour = int(s[:2]) % 12

    if s[-2:] == 'PM':
        hour += 12

    return f'{hour:02d}{s[2:-2]}'


if __name__ == '__main__':
    s = input().strip()
    result = timeConversion(s)

    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        fptr.write(result + '\n')
