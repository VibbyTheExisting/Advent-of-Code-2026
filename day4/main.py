inp = open("day4/input.txt", "r").read().strip().split("\n")

def part1(ls):
  res = 0
  for barcode in ls:
    for i in range(1, len(barcode)+1):
      substring = barcode[:i]
      for j,v in enumerate(substring):
        if len(all_next:=set(barcode[index] for index in range(j, len(barcode), len(substring)) if barcode[index] != "?")) > 1 or (v != "?" and all_next.pop() != v): 
          break
      else:
        res += i
        break
  return res

print("Part 1:", part1(inp))
print("Part 2:", part1(["".join(inp)]))