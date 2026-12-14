
import sys

def solve(arr):
    balance = 0
    first_seen = {0: 0}

    best_length = 0
    best_start = -1
    best_end = -1

    for i, value in enumerate(arr, start=1):
        balance += 1 if value == 1 else -1

        if balance in first_seen:
            start = first_seen[balance] + 1
            length = i - first_seen[balance]

            if (length > best_length or
                (length == best_length and
                 length > 0 and start < best_start)):
                best_length = length
                best_start = start
                best_end = i
        else:
            first_seen[balance] = i

    return best_length, best_start, best_end


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    pos = 1
    results = []

    for _ in range(t):
        n = data[pos]
        pos += 1

        arr = data[pos:pos + n]
        pos += n

        results.append(" ".join(map(str, solve(arr))))

    print("\n".join(results))


if __name__ == "__main__":
    main()
