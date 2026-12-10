from collections import deque
from heapq import heappop, heappush, heapify

inp = open("day10/input.txt", "r").read().strip().split("\n\n")

grids = []
for board in inp:
  grids.append({(x + y*1j):c for y,r in enumerate(board.strip().split("\n")) for x,c in enumerate(r)})

def nearest_S(grid, pos):
  seen = set()
  queue = deque(((pos, 0),))
  steps = 0
  while queue:
    pos, steps = queue.popleft()
    if pos in seen:
      continue
    seen.add(pos)
    if grid[pos] == "S":
      break
    for n in (1,1j):
      for m in (-1,1):
        if grid[pos+n*m] == "#":
          continue
        queue.append((pos+n*m, steps+1))
  return steps

def p1():
  res = 1
  for grid in grids:
    robots = [key for key,val in grid.items() if val == "@"]
    total_steps = 0
    for robot in robots:
      total_steps+=nearest_S(grid, robot)
    res *= total_steps
  return res

def p2():
  res = 1
  for grid in grids:
    map_to_s = {}
    robots = []
    for key,val in grid.items():
      if val == "#": continue
      if val == "@": robots.append(key)
      map_to_s[key] = nearest_S(grid, key)

    seen = set()
    shelters = []
    for pos,val in grid.items():
      if val == "S":
        shelters.append(pos)

    def get_dists(robots):
      return max(map_to_s[r] for r in robots)

    counter = 0
    heap = [(get_dists(robots), 0, counter, robots)]
    heapify(heap)
    while heap:
      dist, steps, _, poses = heappop(heap)
      if dist - steps == 0:
        break
      if (t:=tuple(poses)) in seen:
        continue
      seen.add(t)
      for n in (1,1j):
        for m in (-1,1):
          new_poses = poses.copy()
          for index,p in enumerate(poses):
            if grid[p+n*m] == "#":
              continue
            new_poses[index] += n*m
          counter+=1
          heappush(heap, (steps+1+get_dists(new_poses), steps+1, counter, new_poses))

    res *= steps
  return res

print("Part 1:", p1())
print("Part 2:", p2())