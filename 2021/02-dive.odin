package aoc_2021_02

import "core:os"
import "core:fmt"
import "core:strings"
import "core:strconv"

main :: proc() {
  data, _ := os.read_entire_file(os.args[1], context.allocator)
  it := string(data)
  p1 : [2]int
  p2 : [3]int
  for line in strings.split_lines_iterator(&it) {
    cmd, _, arg := strings.partition(line, " ")
    n, _ := strconv.parse_int(arg)
    switch cmd {
    case "forward":
      p1.x += n
      p2.x += n
      p2.y += p2.z * n
    case "down":
      p1.y += n
      p2.z += n
    case "up":
      p1.y -= n
      p2.z -= n
    }
  }
  fmt.println(p1.x * p1.y, p2.x * p2.y)
}
