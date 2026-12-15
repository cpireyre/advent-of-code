package aoc_2021_03

import "core:fmt"
import "core:math/bits"
import "core:os"
import "core:strings"
import "core:strconv"
import ba "core:container/bit_array"

main :: proc() {
  data, _ := os.read_entire_file(os.args[1], context.allocator)
  lines   := strings.split_lines(string(data))

  size : uint = len(lines[0])
  xs   : [dynamic]int

  for line in lines {
    x, _ := strconv.parse_int(line, 2)
    append(&xs, x)
  }

  gamma, epsilon := 0, 0
  for k in 0..< size {
    b      := mcb(xs[:], size, k)
    gamma   = (gamma   << 1) | b
    epsilon = (epsilon << 1) | (~b & 1)
  }
  fmt.println(gamma, epsilon, gamma * epsilon)
  ys := xs[:]
  zs := xs[:]
  for k in 0..< size {
    if len(ys) > 1 {
      ys = criterion(ys[:], size, k, true)
    }
    if len(zs) > 1 {
      zs = criterion(zs[:], size, k, false)
    }
    if len(zs) == 1 && len(ys) == 1 {
      fmt.println(ys[0], zs[0], ys[0] * zs[0])
    }
  }
}

mcb :: proc(xs : []int, size, rank: uint) -> int {
  count  := 0
  for x in xs {
    count += left_bit(x, size, rank)
  }
  return int(2 * count >= len(xs))
}

left_bit :: proc(n : int, size, rank : uint) -> int {
  rshift : uint = size - rank - 1
  return (n >> rshift) & 1
}

criterion :: proc(xs : []int, size, rank: uint, crit: bool) -> []int {
  res : [dynamic]int
  b   := mcb(xs, size, rank)
  for x in xs {
    match := left_bit(x, size, rank) == b
    if match == crit {
      append(&res, x)
    }
  }
  return res[:]
}
