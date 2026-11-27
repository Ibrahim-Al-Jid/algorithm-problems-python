"""Problem 4 - Birthday Cake Candles.

Given the candle heights, return
  * the tallest height,
  * how many candles have that height,
  * whether the tallest candles sit symmetrically around the centre
    (position i is tallest  <=>  position n-1-i is tallest).
If they are not symmetric, `make_symmetric` rearranges the candles so they are
(when that is possible).
"""


def birthday_cake_candles(candles):
    """Return (max_height, count_of_tallest, is_symmetric). One pass, O(n)."""
    if len(candles) == 0:
        raise ValueError("need at least one candle")
    tallest = candles[0]
    for h in candles:
        if h > tallest:
            tallest = h
    count = 0
    for h in candles:
        if h == tallest:
            count += 1
    return tallest, count, _is_symmetric(candles, tallest)


def _is_symmetric(candles, tallest):
    n = len(candles)
    for i in range(n // 2):
        if (candles[i] == tallest) != (candles[n - 1 - i] == tallest):
            return False
    return True


def make_symmetric(candles):
    """Rearrange so the tallest candles are mirrored around the centre.

    Returns a new list, or None when impossible (an even number of positions
    with an odd number of tallest candles, e.g. [5, 1]).
    """
    tallest, count, symmetric = birthday_cake_candles(candles)
    if symmetric:
        return list(candles)
    n = len(candles)
    if n % 2 == 0 and count % 2 == 1:
        return None
    others = [h for h in candles if h != tallest]
    result = [None] * n
    left = 0
    remaining = count
    if remaining % 2 == 1:                  # odd count -> one goes in the middle
        result[n // 2] = tallest
        remaining -= 1
    while remaining > 0:
        result[left] = tallest
        result[n - 1 - left] = tallest
        left += 1
        remaining -= 2
    k = 0
    for i in range(n):
        if result[i] is None:
            result[i] = others[k]
            k += 1
    return result


def main():
    n = int(input("Number of candles: "))
    candles = [int(x) for x in input("Heights (space separated): ").split()]
    if len(candles) != n:
        raise SystemExit("Expected %d heights, got %d" % (n, len(candles)))
    tallest, count, symmetric = birthday_cake_candles(candles)
    print("Max height:", tallest)
    print("Number of tallest candles:", count)
    print("Is symmetric:", symmetric)
    if not symmetric:
        fixed = make_symmetric(candles)
        print("Symmetric arrangement:", fixed if fixed is not None else "not possible")


if __name__ == "__main__":
    main()
