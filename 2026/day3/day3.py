#!/usr/bin/env python3

inp = "/home/basso/AOC/2026/day3/day3.txt"

with open(inp) as treemap:
<<<<<<< HEAD
    
    treemap = treemap.read()
    print(type(treemap),treemap)

    grid = treemap.split('\n')
    
    for y, row in enumerate(grid):
        for x, landmark in enumerate(row):
            if landmark == '#':
                print(landmark, x, y)

=======
    grid = treemap.readlines()
    #print (grid)

    square_count=0

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "#":
                for i in range(1, len(grid[0])):
                    if x+i >= len(grid[0]) or y+i >= len(grid):
                        continue
                    if grid[y][x+i] == "#" and grid[y+i][x] == "#" and grid[y+i][x+i] == "#":
                        square_count += 1

    print(square_count)
>>>>>>> 10ae199 (day3 pt1 ok)
