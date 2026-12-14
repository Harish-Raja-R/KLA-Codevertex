
import sys

def solve(grid, rows, cols):
    left = [[0] * cols for _ in range(rows)]
    right = [[0] * cols for _ in range(rows)]
    up = [[0] * cols for _ in range(rows)]
    down = [[0] * cols for _ in range(rows)]

    # Consecutive ones from the left and from above
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                left[i][j] = 1 + (left[i][j - 1] if j > 0 else 0)
                up[i][j] = 1 + (up[i - 1][j] if i > 0 else 0)

    # Consecutive ones from the right and from below
    for i in range(rows - 1, -1, -1):
        for j in range(cols - 1, -1, -1):
            if grid[i][j] == 1:
                right[i][j] = 1 + (
                    right[i][j + 1] if j + 1 < cols else 0
                )
                down[i][j] = 1 + (
                    down[i + 1][j] if i + 1 < rows else 0
                )

    best_order = 0
    best_row = -1
    best_col = -1

    # Row-major traversal guarantees topmost, then leftmost tie-breaking
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                order = min(
                    left[i][j],
                    right[i][j],
                    up[i][j],
                    down[i][j]
                )

                if order > best_order:
                    best_order = order
                    best_row = i
                    best_col = j

    return best_order, best_row, best_col


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    pos = 1
    answers = []

    for _ in range(t):
        rows, cols = data[pos], data[pos + 1]
        pos += 2

        grid = []
        for _ in range(rows):
            grid.append(data[pos:pos + cols])
            pos += cols

        order, row, col = solve(grid, rows, cols)
        answers.append(f"{order} {row} {col}")

    print("\n".join(answers))


if __name__ == "__main__":
    main()
