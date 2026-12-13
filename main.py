
import os
import re
file, = os.listdir('/input')
out = open('/output/' + file[:-2] + 'out', 'w')
for rows in re.split('\d.*', open('/input/' + file).read())[2:]:
    size = rows.find('\n', 1)
    rows = size * '#' + rows + size * '#'
    start = rows.find('E')
    dist = [-1] * len(rows)
    dist[start] = 0
    queue = [start]
    for node in queue:
        for nxt in node + 1, node - 1, node + size, node - size:
            if rows[nxt] > '#' and dist[nxt] == -1:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    print(dist[rows.find('S')], file=out)