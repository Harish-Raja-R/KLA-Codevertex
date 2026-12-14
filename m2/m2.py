
import sys

def solve(h):
    n = len(h)
    left, right = 0, n - 1

    best_capacity = 0
    best_left = 1
    best_right = 1

    while left < right:
        capacity = (right - left) * min(h[left], h[right])

        if capacity > best_capacity:
            best_capacity = capacity
            best_left = left + 1
            best_right = right + 1

        elif capacity == best_capacity:
            if (left + 1 < best_left or
                (left + 1 == best_left and right + 1 < best_right)):
                best_left = left + 1
                best_right = right + 1

        if h[left] < h[right]:
            left += 1
        else:
            right -= 1

    return best_capacity, best_left, best_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    t = data[0]
    pos = 1
    output = []

    for _ in range(t):
        n = data[pos]
        pos += 1

        heights = data[pos:pos + n]
        pos += n

        output.append(" ".join(map(str, solve(heights))))

    print("\n".join(output))


if __name__ == "__main__":
    main()
