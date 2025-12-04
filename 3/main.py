from pathlib import Path
from os import PathLike
from typing import Optional
import operator


def max_value_and_index(l):
    max_idx, max_val = max(enumerate(l), key=operator.itemgetter(1))
    return max_idx, max_val


def as_list(data: str) -> list[int]:
    return [int(x) for x in data]


def part1(lines: list[list[int]]) -> list[int]:
    max_joltages = []
    for line in lines:
        max_left_idx, max_left_val = max_value_and_index(line[:-1])
        max_right_idx, max_right_val = max_value_and_index(line[max_left_idx + 1:])
        
        max_joltages.append(max_left_val * 10 + max_right_val)

    return max_joltages
    
def main(path: PathLike | str = Path(__file__).parent / 'input') -> None:
    testdata = [as_list(x.strip()) for x in 
                '''987654321111111
                811111111111119
                234234234234278
                818181911112111'''.splitlines()]


    assert sum(part1(testdata)) == 357
    
    lines = Path(path).read_text().strip().splitlines()
    input_data = [as_list(x) for x in lines]
    print(sum(part1(input_data)))
    
        
if __name__ == "__main__":
    main()