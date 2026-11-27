"""Problem 9 - Distinct values in a stream.

Count distinct values while reading one element at a time (the array is never
stored). Values are in [-1,000,000 .. 1,000,000].

count_distinct_stream      uses a bitmap of 2,000,001 flags (about 2 MB): memory
                           is fixed no matter how long the stream is.
count_distinct_stream_set  uses a set: memory grows with the number of distinct
                           values (at most N, so up to ~100,000 here).
Both are O(n) time.
"""

LOW, HIGH = -1_000_000, 1_000_000


def count_distinct_stream(stream):
    seen = bytearray(HIGH - LOW + 1)
    distinct = 0
    for value in stream:                 # works with any iterable or generator
        if not LOW <= value <= HIGH:
            raise ValueError("value %d outside [%d, %d]" % (value, LOW, HIGH))
        slot = value - LOW
        if not seen[slot]:
            seen[slot] = 1
            distinct += 1
    return distinct


def count_distinct_stream_set(stream):
    seen = set()
    for value in stream:
        seen.add(value)
    return len(seen)


def main():
    n = int(input("Number of elements N: "))

    def read_stream():
        for i in range(n):
            yield int(input("A[%d]: " % i))

    print("Distinct values:", count_distinct_stream(read_stream()))


if __name__ == "__main__":
    main()
