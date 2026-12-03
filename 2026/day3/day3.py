#!/usr/bin/env python3

inp = "/home/basso/AOC/2026/day3/day3.txt"

with open(inp) as treemap:
    
    treemap = treemap.read()
    print(type(treemap),treemap)

    grid = treemap.split('\n')
    
    for y, row in enumerate(grid):
        for x, landmark in enumerate(row):
            if landmark == '#':
                print(landmark, x, y)

