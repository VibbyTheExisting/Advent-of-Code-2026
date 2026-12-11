inp = open("day11/input.txt", "r").read().strip().split("\n")

def p1():
  acc = 2026
  for line in inp:
    acc = eval(inst + " else acc") if "if" in (inst:=line.split("= ")[1]) else eval(inst)
  return acc

def transform(line, _range):
  line = line.split(" if")[0]
  if "acc +" in line:
    num = int(line.split("acc + ")[1])
    return (_range[0] + num, _range[1] + num)
  else:
    num = int(line.split(" - acc")[0].split("= ")[1])
    return (num - _range[1], num - _range[0])

memo = {}
def p2(index, minimum, maximum):
  if (index, minimum, maximum) in memo:
    return memo[(index, minimum, maximum)]
  if minimum > maximum:
    return 0
  if index == len(inp):
    memo[(index, minimum, maximum)] = 1 if minimum <= 2026 <= maximum else 0
    return memo[(index, minimum, maximum)]
  if "if" not in inp[index]:
    memo[(index, minimum, maximum)] = p2(index+1, *transform(inp[index], (minimum, maximum)))
  else:
    num = int(inp[index].split(" ")[-1])
    if "<" in inp[index]:
      memo[(index, minimum, maximum)] = p2(index+1, *transform(inp[index], (minimum, min(maximum, num-1)))) + p2(index+1, max(minimum, num), maximum)
    else:
      memo[(index, minimum, maximum)] = p2(index+1, minimum, min(maximum, num)) + p2(index+1, *transform(inp[index], (max(minimum, num+1), maximum)))
  return memo[(index, minimum, maximum)]

print("Part 1:", p1())
print("Part 2:", p2(0, float("-inf"), float("inf")))