from pathlib import Path
from os import PathLike
from typing import Optional


def part1(lines: list[str]) -> None:
    state = [50]
    
    for move in lines:
        
        current = state[-1]
        if move[0] == 'L':
            state.append((current - int(move[1:])) % 100)
        elif move[0] == 'R':
            state.append((current + int(move[1:])) % 100)
        else:
            raise ValueError(f"Invalid move: {move}")
        
         
    print(sum(1 for x in state if x == 0))


def part2(lines: list[str]) -> None:
    state: list[tuple[int, Optional[int], Optional[int], Optional[int],]] = [(50, None, None, None)]
    
    for move in lines:
        
        current = state[-1][0]
        nmove = int(move[1:])
        if move[0] == 'L':
            state.append(
                ((current - nmove) % 100, current - nmove, current, -nmove)
            )
        elif move[0] == 'R':
            state.append(
                ((current + nmove) % 100, current + nmove, current, nmove)
            )
        else:
            raise ValueError(f"Invalid move: {move}")
        
    
    print('\n'.join(f"{position:4} | {uposition} | {oposition} | {omove}" for position, uposition, oposition, omove in state))
    print(sum(1 for position, uposition, _, _ in state if position == 0 or (uposition is not None and (uposition > 100 or uposition < 0))))


def main(data: PathLike | str = 'input') -> None:
    data = Path(data).read_text().strip()
    lines = data.splitlines()
    
    part1(lines)
    part2(lines)
        
        
if __name__ == "__main__":
    main()