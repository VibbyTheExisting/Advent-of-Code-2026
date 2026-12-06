from collections import deque
inp = open("day6/input.txt", "r").read().strip().split("\n")

def get_shortest(point1, point2):
  queue = deque(((point1, [point1]),))
  seen = set()
  while queue:
    point, path = queue.pop()
    if point == point2:
      return path
    for _next in d[point]:
      if _next in seen:
        continue
      seen.add(_next)
      queue.appendleft((_next, path+[_next]))
  raise ValueError("No Path.")

d = {}
for line in inp:
  key, vals = line.split("-")
  key = int(key)
  vals = map(int, vals.split(","))
  if key not in d:
    d[key] = set()
  for v in vals:
    d[key].add(v)
    if v not in d:
      d[v] = set()
    d[v].add(key)
corners = [x for x in d if len(d[x]) == 2]
path12, path34 = [], []
i = 1
while len(path12)**2 != len(d) or all([x in path34 for x in path12]):
  path12 = get_shortest(corners[0], corners[i])
  other = [corners[j] for j in (1,2,3) if j != i]
  path34 = get_shortest(other[0], other[1])
  i += 1

def part1():
  midpoint = get_shortest(path12[len(path12) // 2], path34[len(path34) // 2])
  return (midpoint[len(midpoint) // 2])

def part2():
  global path12
  length = len(path12)

  grid = [[None for _ in range(length)] for __ in range(length)]
  grid[0] = path12.copy()
  grid[-1] = path34.copy()

  if len(get_shortest(path12[0], path34[0])) != len(path12):
    path12 = path12[::-1]

  for i in range(length):
    secant = get_shortest(path12[i], path34[i])
    for j in range(length):
      grid[j][i] = secant[j]
  ac1, ac2 = (47,30), (29,59)
  p1,p2,p2026 = None, None, None
  for i in range(length):
    for j in range(length):
      if grid[i][j] == 1:
        p1 = (i,j)
      if grid[i][j] == 2:
        p2 = (i,j)
      if grid[i][j] == 2026:
        p2026 = (i,j)
  dx = ((ac2[0] - ac1[0]) / (p2[0] - p1[0]))
  dy = ((ac2[1] - ac1[1]) / (p2[1] - p1[1]))
  coords = [0,0]
  if (p2026[0] - p1[0]) / (p2[0] - p1[0]) > 0:
    coords[0] = ac1[0] + dx * (p2026[0] - p1[0])
  else:
    coords[0] = ac1[0] - dx * (p2026[0] - p1[0])

  if (p2026[1] - p1[1]) / (p2[1] - p1[1]) > 0:
    coords[1] = ac1[1] + dy * (p2026[1] - p1[1])
  else:
    coords[1] = ac1[1] - dy * (p2026[1] - p1[1])

  return tuple(map(int, coords))

print("Part 1:", part1())
print("Part 2:", part2())