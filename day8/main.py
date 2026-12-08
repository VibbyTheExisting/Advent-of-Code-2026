seed, start, length = [x.split(": ")[1] for x in open("day8/input.txt", "r").read().strip().split("\n")]
start, length = int(start), int(length)
def p1():
  full = seed
  i = 0
  while len(full) < start + length:
    full += full[i:2*i+1][::-1]
    i += 1
  print(" ".join([a for a in full[:20]]))
  return full[start-1:start+length-1]

def recur(index):
  if index < len(seed):
    return seed[int(index)]
  i = (-1 + (1 + 8 * (index-len(seed))) ** 0.5)//2
  tri = i*(i+1)/2
  return recur(2*i - (index - len(seed) - tri))

def p2():
  return "".join([recur(i) for i in range(100000000000000+start-1, 100000000000000+start+length-1)])

print("Part 1:", p1())
print("Part 2:", p2())