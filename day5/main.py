from itertools import product
from collections import deque

inp = [x[1:-1] for x in open("day5/input.txt").read().strip().split()]

def evaluate_instruction(number, instruction):
  if not number:
    number = "0"
  if instruction.startswith("*"):
    return str(int(number) * int(instruction[1:]))
  if instruction.startswith("/"):
    return str(int(number) // int(instruction[1:]))
  if "->" in instruction:
    return number.replace(*instruction.split("->"))
  if instruction == "oct":
    return oct(int(number))[2:]
  if instruction == "bksp":
    return number[:-1]
  return number + instruction

def part1():
  p1 = 0
  seen = set()
  for count in range(1,4):
    for insts in product(inp, repeat=count):
      num = "0"
      for i in insts:
        num = evaluate_instruction(num, i)
        if not num: num = "0"
      num = int(num)
      if num in seen:
        continue
      if num:
        p1 += num
        seen.add(num)
  return p1

def part2():
  seen = set()
  queue = deque(["0"])
  while queue:
    cur_num = queue.pop()
    for i in inp:
      new_num = evaluate_instruction(cur_num, i)
      if not new_num:
        continue
      new_num = int(new_num)
      if new_num >= 10000 or new_num in seen:
        continue
      queue.appendleft(str(new_num))
      seen.add(new_num)
  return sum(seen)

print("Part 1:", part1())
print("Part 2:", part2())