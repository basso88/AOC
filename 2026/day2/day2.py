#!/usr/bin/env python3

inpt = "/Users/marco/Developer/advent_of_code/2026/day2/day2.txt"

waypoints = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}

tot_distance = 0
with open(inpt) as code:
    code = code.read().strip()
    for n in range(len(code)-1):
        d = waypoints[code[n+1]] - waypoints[code[n]]
        if d <= 0:
            d = d+6
        tot_distance += d


print(tot_distance)

#only works by putting an "r" as the first character in the input 
    
