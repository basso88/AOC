
def distance(x1,y1,z1, x2,y2,z2):
    d = ((float(x1) - float(x2))**2 + (float(y1) - float(y2))**2 + (float(z1) - float(z2))**2)**0.5
    return round(d, 2)


inp = "/Users/marco/Developer/advent_of_code/2025/day8/example.txt"
filehanl = open(inp)
rows = filehanl.readlines()

coord_list = []
for row in rows:
    coordinates = row.strip().split(',')
    coord_list.append(coordinates)
    

distance_list = []  
for c in coord_list:
    x1, y1, z1 = c[0], c[1], c[2]
    for i in range(len(coord_list)):
        x2, y2, z2 = coord_list[i][0], coord_list[i][1], coord_list[i][2]
        if c == coord_list[i]:
            continue
        pair_distance = (c, coord_list[i], distance(x1,y1,z1,x2,y2,z2))
        distance_list.append(pair_distance)

    
        
distance_list = sorted(distance_list, key=lambda x: x[2])


group_list = []
for i in range(len(distance_list)):
    if i+1 < len(distance_list):
        if distance_list[i][2] == distance_list[i+1][2]:
            continue
        print(distance_list[i])
        
    
        
    


# circuit_count = {}
# for g in groups_list:
#     if g[1] not in circuit_count:
#         circuit_count[g[1]]=1
#     else:
#         circuit_count[g[1]] += 1

# print(groups_list, '\n')
# print(sorted(circuit_count.items(), key=lambda x : x[1], reverse=True))