
import sys

def solve(matrix, rows, cols, threshold):
    i = rows - 1
    j = 0
    hot_cells = 0

    while i >= 0 and j < cols:
        if matrix[i][j] >= threshold:
            hot_cells += cols - j
            i -= 1
        else:
            j += 1

    return hot_cells


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))

    if not data:
        return

    t = data[0]
    pos = 1
    results = []

    for _ in range(t):
        rows = data[pos]
        cols = data[pos + 1]
        threshold = data[pos + 2]
        pos += 3

        matrix = []
        for _ in range(rows):
            matrix.append(data[pos:pos + cols])
            pos += cols

        results.append(str(solve(matrix, rows, cols, threshold)))

    print("\n".join(results))


if __name__ == "__main__":
    main()
