#!/usr/bin/env python3

input = "/Users/marco/Developer/advent_of_code/2026/day1/day1.txt"

with open(input) as inp:
    ids_count = {}
    for line in inp:
        line = line.strip()
        if line not in ids_count:
            ids_count[line] = 1
        else:
            ids_count[line] += 1

    ids_list=(sorted(ids_count.items(), key=lambda x:x[1], reverse=True))
    
    result=1
    for i in ids_list[-3:]:
        result *= int(i[0])

    print(result)
