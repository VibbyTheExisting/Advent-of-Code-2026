from itertools import combinations
import sys
sys.setrecursionlimit(140**2)

inp = [list(x) for x in open("day9/input.txt", "r").read().strip().split("\n")]
# inp = [list(x) for x in """...#..
# ......
# F...F.
# L..7..
# ......
# ...#..""".split("\n")]
# inp = [list(x) for x in """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# ..........""".split("\n")]
rows, cols = len(inp), len(inp[0])

# (vert,horiz)

def get_char(dir1, dir2):
  if dir1 == (-1,0):
    if dir2 == (1,0):
      return "|"
    elif dir2 == (0,-1):
      return "J"
    elif dir2 == (0,1):
      return "L"
  elif dir1 == (1,0):
    if dir2 == (-1,0):
      return "|"
    elif dir2 == (0,-1):
      return "7"
    elif dir2 == (0,1):
      return "F"
  elif dir1 == (0,-1):
    if dir2 == (0,1):
      return "-"
    elif dir2 == (-1,0):
      return "J"
    elif dir2 == (1,0):
      return "7"
  elif dir1 == (0,1):
    if dir2 == (0,-1):
      return "-"
    elif dir2 == (-1,0):
      return "L"
    elif dir2 == (1,0):
      return "F"
  print("BROKEN")
  breakpoint()

def get_surround(ls, i, j):
  forced = []
  sides = []
  if i > 0: 
    if ls[i-1][j] in "|F7":
      forced.append((-1,0))
      sides.append((-1,0))
    elif ls[i-1][j] == ".":
      sides.append((-1,0))
  if i < rows - 1:
    if ls[i+1][j] in "|LJ":
      forced.append((1,0))
      sides.append((1,0))
    elif ls[i+1][j] == ".":
      sides.append((1,0))
  if j > 0:
    if ls[i][j-1] in "-FL":
      forced.append((0,-1))
      sides.append((0,-1))
    elif ls[i][j-1] == ".":
      sides.append((0,-1))
  if j < cols - 1:
    if ls[i][j+1] in "-7J":
      forced.append((0,1))
      sides.append((0,1))
    elif ls[i][j+1] == ".":
      sides.append((0,1))
  if len(forced) > 2:
    return None
  if len(forced) == 2:
    return [forced]
  return [sides] if len(sides) == 2 else [(forced[0], s) for s in sides if s != forced[0]] if forced else list(combinations(sides, 2))

def printboard(ls):
  print("\n".join(["".join(x) for x in ls]))

def get_time(state):
  time_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
  time = 0
  for i in range(len(state)):
    for j in range(len(state[0])):
      time += time_dict.get(state[i][j], 0) * (1 + i + j * 1000)
  return time

def p1():
  changed = True
  while changed:
    changed = False
    for i in range(rows):
      for j in range(cols):
        if inp[i][j] != ".":
          continue
        options = get_surround(inp, i, j)
        if len(options) != 1:
          continue
        inp[i][j] = get_char(options[0][0], options[0][1])
        # print(i,j)
        # printboard(inp)
        # print()
        changed = True

  return get_time(inp)

def most_constr(state):
  index, connections = -1, list(range(7))
  for i in range(rows):
    for j in range(cols):
      if state[i][j] == ".":
        possibilities = get_surround(state, i, j)
        if possibilities is None or len(possibilities) == 0:
          return None
        if len(possibilities) < len(connections):
          index = (i,j)
          connections = possibilities
  return index, connections

def backtrack(state):
  res = most_constr(state)
  if res is None:
    return None
  index, connections = res
  if index == -1:
    return state
  i,j = index
  for connection in connections:
    char = get_char(*connection)
    new_state = [x.copy() for x in state]
    new_state[i][j] = char
    if (checked:=check(new_state, i, j)) is not None:
      if (result:=backtrack(checked)) is not None:
        return result
  return None


def check(state, i, j):
  for a in range(rows):
    for b in range(cols):
      if state[a][b] == ".":
        break
    else:
      continue
    break
  else:
    return state
  prev_i, prev_j = -1,-1
  new_i, new_j = i, j
  count = 0
  while (c:=state[new_i][new_j]) != ".":
    match (c):
      case "|":
        if prev_i == -1 and prev_j == -1:
          inc = (1,0)
        else:
          inc = (new_i-prev_i,0)
      case "-":
        if prev_i == -1 and prev_j == -1:
          inc = (0,1)
        else:
          inc = (0,new_j-prev_j)
      case "7":
        if (prev_i == -1 and prev_j == -1) or (prev_j == new_j - 1):
          inc = (1,0)
        else:
          inc = (0,-1)
      case "J":
        if (prev_i == -1 and prev_j == -1) or (prev_j == new_j - 1):
          inc = (-1,0)
        else:
          inc = (0,-1)
      case "L":
        if (prev_i == -1 and prev_j == -1) or (prev_i == new_i - 1):
          inc = (0,1)
        else:
          inc = (-1,0)
      case "F":
        if (prev_i == -1 and prev_j == -1) or (prev_i == new_i + 1):
          inc = (0,1)
        else:
          inc = (1,0)
    prev_i, prev_j = new_i, new_j
    new_i, new_j = new_i+inc[0], new_j+inc[1]
    count+=1
    if new_i == i and new_j == j:
      return None
  return state


def p2():
  state = backtrack(inp)
  # printboard(state)
  return get_time(state)

print("Part 1:", p1())
print("Part 2:", p2())

# < 8793575679