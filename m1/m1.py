
import sys

def smallest_rotation(s):
    n = len(s)
    if n <= 1:
        return s

    doubled = s + s
    i, j, k = 0, 1, 0

    while i < n and j < n and k < n:
        a = doubled[i + k]
        b = doubled[j + k]

        if a == b:
            k += 1
        else:
            if a > b:
                i += k + 1
                if i <= j:
                    i = j + 1
            else:
                j += k + 1
                if j <= i:
                    j = i + 1
            k = 0

    start = min(i, j)
    return doubled[start:start + n]


def solve(readings):
    freq = {}

    for s in readings:
        name = smallest_rotation(s)
        freq[name] = freq.get(name, 0) + 1

    distinct = len(freq)
    largest = max(freq.values(), default=0)
    names = sorted(freq)

    return " ".join(map(str, [distinct, largest] + names))


def main():
    data = sys.stdin.read().split()
    pos = 0

    if not data:
        return

    t = int(data[pos])
    pos += 1

    output = []

    for _ in range(t):
        n = int(data[pos])
        pos += 1

        readings = data[pos:pos + n]
        pos += n

        output.append(solve(readings))

    sys.stdout.write("\n".join(output) + "\n")


if __name__ == "__main__":
    main()
