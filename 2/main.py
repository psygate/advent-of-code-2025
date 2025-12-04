from pathlib import Path
from os import PathLike
from typing import Optional


def test(ranges: list[tuple[int, int]]) -> list[int]:
    invalid_numbers = []
    
    for ll, ul in ranges:
        for i in range(ll, ul + 1):
            n = str(i)
            if len(n) % 2 == 0 and n[:len(n)//2] == n[len(n)//2:]:
                invalid_numbers.append(i)
            elif n[:len(n)//2] == n[len(n)//2:]:
                invalid_numbers.append(i)

    return invalid_numbers


part1 = test



def as_ranges(data: str) -> list[tuple[int, int]]:
    lines = data.split(',')
    return [(int(x), int(y)) for x, y in (r.split('-') for r in lines)]


def main(data: PathLike | str = 'input') -> None:
    testdata = ''.join(x.strip() for x in """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,
                1698522-1698528,446443-446449,38593856-38593862,565653-565659,
                824824821-824824827,2121212118-2121212124""".split())
    
    assert sum(test(as_ranges(testdata))) == 1227775554
    
    print(sum(part1(as_ranges(Path(data).read_text().strip()))))
        
        
if __name__ == "__main__":
    main()