
#!/bin/python3

import os
from collections import Counter

def matchingStrings(stringList, queries):
    frequency = Counter(stringList)

    result = []

    for query in queries:
        result.append(frequency[query])

    return result


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    stringList_count = int(input().strip())

    stringList = []

    for _ in range(stringList_count):
        stringList.append(input())

    queries_count = int(input().strip())

    queries = []

    for _ in range(queries_count):
        queries.append(input())

    result = matchingStrings(stringList, queries)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')
    fptr.close()
