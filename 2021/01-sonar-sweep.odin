package aoc_2021_01

import "core:fmt"
import "core:math"
import "core:os"
import "core:strconv"
import "core:strings"

main :: proc() {
  defer free_all(context.temp_allocator)
  xs := read_ints(os.args[1], context.temp_allocator)
  p1 := count_increasing(xs, 1)
  p2 := count_increasing(xs, 3)
  fmt.println(p1, p2)
}

read_ints :: proc(path: string, allocator := context.allocator) -> []int {
  data, err := os.read_entire_file(path, allocator)
  it := string(data)
  xs := make([dynamic]int, context.temp_allocator)
  for line in strings.split_lines_iterator(&it) {
    n, _ := strconv.parse_int(line)
    append(&xs, n)
  }
  return xs[:]
}

count_increasing :: proc(xs: []int, size: int) -> (res: int) {
  prev := max(int)
  for i in 0..= len(xs) - size {
    ys := xs[i:][:size]
    curr := math.sum(ys)
    res += int(curr > prev)
    prev = curr
  }
  return
}
