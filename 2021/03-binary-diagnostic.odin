package aoc_2021_03

import "core:fmt"
import "core:os"
import "core:strings"
import "core:strconv"

main :: proc() {
  context.allocator = context.temp_allocator
  defer free_all(context.allocator)
  data := os.read_entire_file(os.args[1], context.allocator) or_else panic("read")

  size : uint
  xs   : [dynamic]int
  it := string(data)
  for line in strings.split_lines_iterator(&it) {
    x := strconv.parse_int(line, 2) or_else panic("strconv")
    append(&xs, x)
    size = len(line)
  }

  G := 0
  for k in 0..< size do G = G << 1 | mcb(xs[:], size, k)
  E := G ~ (1 << size - 1)
  fmt.println(G, E, G * E)
  ys, zs := xs[:], xs[:]
  for k in 0..< size {
    if len(ys) > 1 do ys = criterion(ys, size, k, true)
    if len(zs) > 1 do zs = criterion(zs, size, k, false)
    if len(ys) | len(zs) == 1 do break
  }
  fmt.println(ys[0], zs[0], ys[0] * zs[0])
}

mcb :: proc(xs: []int, size, rank: uint) -> int {
  count  := 0
  for x in xs do count += left_bit(x, size, rank)
  return int(2 * count >= len(xs))
}

left_bit :: proc(n: int, size, rank: uint) -> int {
  rshift : uint = size - rank - 1
  return (n >> rshift) & 1
}

criterion :: proc(xs: []int, size, rank: uint, crit: bool) -> []int {
  res := make([dynamic]int, 0, len(xs))
  b   := mcb(xs, size, rank)
  for x in xs {
    match := left_bit(x, size, rank) == b
    if match == crit do append(&res, x)
  }
  return res[:]
}
