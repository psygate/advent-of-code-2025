import operator
import time
from copy import copy
from os import PathLike
from pathlib import Path
from typing import Optional


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, *args):
        self.end = time.perf_counter()
        self.duration = self.end - self.start
        print(f"Execution took {self.duration:.6f} seconds")


def mark(lines: list[str]):
    nlines = []
    for y in range(len(lines)):
        nlines.append(copy(lines[y]))
        
        for x in range(len(lines[y])):
            if lines[y][x] != '@': continue
            
            neighbours = 0
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]:
                if y + dy < 0 or y + dy >= len(lines) or x + dx < 0 or x + dx >= len(lines[y]):
                    continue
                
                if lines[y + dy][x + dx] == '@':
                    neighbours += 1
            
            if neighbours < 4:
                line = nlines[y]
                line = line[:x] + 'x' + line[x+1:]
                nlines[y] = line
    
    return nlines


def part1(lines: list[str]):
    return ''.join(mark(lines)).count('x')


def part2(lines: list[str]) -> int:
    last_mark = ''.join(lines)
    while True:
        lines = mark(lines)
        current_mark = ''.join(lines)
        if current_mark == last_mark:
            break
        last_mark = current_mark
    
    return ''.join(lines).count('x')


def main(path: PathLike | str = Path(__file__).parent / 'input') -> None:
    testdata = [l.strip() for l in'''
                ..@@.@@@@.
                @@@.@.@.@@
                @@@@@.@.@@
                @.@@@@..@.
                @@.@@@@.@@
                .@@@@@@@.@
                .@.@.@.@@@
                @.@@@.@@@@
                .@@@@@@@@.
                @.@.@@@.@.
                    '''.splitlines()[1:-1]]

    assert (value := part1(testdata)) == 13, f"unexpected {value=}"
    lines = Path(path).read_text().strip().splitlines()
    with Timer():
        p1 = part1(lines)
    print(p1)
    
    with Timer():
        p2 = part2(lines)
    print(p2)
            
if __name__ == "__main__":
    main()