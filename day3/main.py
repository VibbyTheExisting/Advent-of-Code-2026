ls = open("day3/input.txt", "r").read().strip()
rows, cols = len(ls.split("\n")), len(ls.split("\n")[0])
ls = ls.replace("\n", "")
res = 0
for i,v in enumerate(ls):
  if v in "\n.":
    continue
  for j in range(1, min(cols-i%cols, rows-i//cols)):
    res += ls[i+j] == "#" and ls[i+j*cols] == "#" and ls[i+j+j*cols] == "#"
print("Part 1:", res)

squares = {(i//cols,i%cols) for i,v in enumerate(ls) if v == "#"}
res = 0
seen = set()
for r,c in squares:
  for dx in range(1, cols-c):
    for dy in range(rows-r-1):
      s2 = (r + dy, c + dx)
      s3 = (s2[0] + dx, s2[1] - dy)
      s4 = (s3[0] - dy, s3[1] - dx)
      res += s2 in squares and s3 in squares and s4 in squares
print("Part 2:", res)