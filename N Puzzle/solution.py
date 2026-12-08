import sys
from collections import deque


def solve(k, board):
    size = k * k
    directions = [
        (-1, 0, "UP"),
        (1, 0, "DOWN"),
        (0, -1, "LEFT"),
        (0, 1, "RIGHT"),
    ]

    neighbors = [[] for _ in range(size)]
    for cell in range(size):
        row, col = divmod(cell, k)
        for dr, dc, move in directions:
            nr, nc = row + dr, col + dc
            if 0 <= nr < k and 0 <= nc < k:
                neighbors[cell].append((nr * k + nc, move))

    positions = [0] * size
    for cell, tile in enumerate(board):
        positions[tile] = cell

    locked = set()
    moves = []

    def place(targets):
        # In the goal board, each tile number equals its cell index.
        start = (positions[0],) + tuple(positions[tile] for tile in targets)
        queue = deque([start])
        parent = {start: None}

        while queue:
            state = queue.popleft()
            if state[1:] == targets:
                break

            blank = state[0]
            for next_blank, move in neighbors[blank]:
                if next_blank in locked:
                    continue

                next_state = (next_blank,) + tuple(
                    blank if cell == next_blank else cell
                    for cell in state[1:]
                )
                if next_state not in parent:
                    parent[next_state] = (state, move)
                    queue.append(next_state)
        else:
            raise ValueError("Puzzle is unsolvable")

        path = []
        while parent[state] is not None:
            previous, move = parent[state]
            path.append((state[0], move))
            state = previous

        for next_blank, move in reversed(path):
            blank = positions[0]
            tile = board[next_blank]
            board[blank], board[next_blank] = tile, 0
            positions[tile], positions[0] = blank, next_blank
            moves.append(move)

        locked.update(targets)

    # Fix the bottom rows, leaving two rows at the top.
    for row in range(k - 1, 1, -1):
        for col in range(k - 1, 1, -1):
            place((row * k + col,))
        place((row * k, row * k + 1))

    # Fix the remaining columns from right to left.
    for col in range(k - 1, 1, -1):
        place((col, k + col))

    # Finish the top-left 2x2.
    place((1, k, k + 1))
    return moves


if __name__ == "__main__":
    k, *board = map(int, sys.stdin.buffer.read().split())
    moves = solve(k, board)
    print(len(moves))
    if moves:
        print("\n".join(moves))