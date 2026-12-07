import numpy as np

p2inp = open("day7/input.txt", "r").read().strip().split("\n")
inp = {}
for x in p2inp:
  inp[x.split(" is ")[0]] = x
coords = {}

def get_coords(id):
  if id in coords:
    return coords[id]
  if id not in inp:
    return None
  inst = inp[id]
  if "is at " in inst:
    coords[id] = tuple(map(float, inst.split("is at ")[1].split(",")))
  elif " from " in inst:
    x,y = inst.split(" is ")[1].split(" ")[0].split(",")
    base_coords = get_coords(inst.split("from ")[1])
    coords[id] = (base_coords[0] + float(x), base_coords[1] + float(y))
  elif " is between " in inst:
    a,b = map(get_coords, inst.split("between ")[1].split(" and "))
    coords[id] = ((a[0] + b[0])/2, (a[1] + b[1])/2)
  else:
    print("FAIL.")
    breakpoint()
  return coords[id]

def part2():
  order = {}
  for inst in p2inp:
    id = inst.split(" is ")[0]
    if id not in order:
      order[id] = len(order)
    if " from " in inst:
      id1 = inst.split(" from ")[1]
      if id1 not in order:
        order[id1] = len(order)
    elif " is between " in inst:
      id1, id2 = inst.split("between ")[1].split(" and ")
      if id1 not in order:
        order[id1] = len(order)
      if id2 not in order:
        order[id2] = len(order)
  ## 2 entries for each id, x and y
  A = np.zeros((2*len(p2inp), 2*len(order)))
  b = np.zeros(2*len(p2inp))
  for index,inst in enumerate(p2inp):
    id = inst.split(" is ")[0]
    if "is at " in inst:
      x,y = map(float, inst.split("is at ")[1].split(","))

      # idx = x
      # idy = y

      A[2*index][2*order[id]] = 1
      b[2*index] = x
      A[2*index+1][2*order[id] + 1] = 1
      b[2*index+1] = y
    elif " from " in inst:
      x,y = inst.split(" is ")[1].split(" ")[0].split(",")
      new_id = inst.split("from ")[1]

      # idx - new_idx = x
      # idy - new_idy = y

      A[2*index][2*order[id]] = 1
      A[2*index][2*order[new_id]] = -1
      b[2*index] = float(x)
      A[2*index+1][2*order[id]+1] = 1
      A[2*index+1][2*order[new_id]+1] = -1
      b[2*index+1] = float(y)

    elif " is between " in inst:
      # idx = (id1x + id2x) / 2; idx - 1/2 id1x - 1/2 id2x = 0
      # idy = (id1y + id2y) / 2; idy - 1/2 id1y - 1/2 id2y = 0

      id1, id2 = inst.split("between ")[1].split(" and ")
      A[2*index][2*order[id]] = 1
      A[2*index][2*order[id1]] = -1/2
      A[2*index][2*order[id2]] = -1/2

      A[2*index+1][2*order[id]+1] = 1
      A[2*index+1][2*order[id1]+1] = -1/2
      A[2*index+1][2*order[id2]+1] = -1/2

  # x = np.linalg.pinv(A)@b
  x = A.T@np.linalg.inv(A@A.T)@b
  return (int(float(x[2*order["X"]])), int(float(x[2*order["X"]+1])))

print("Part 1:", tuple(map(int, get_coords("SHOVEL"))))
print("Part 2:", part2())