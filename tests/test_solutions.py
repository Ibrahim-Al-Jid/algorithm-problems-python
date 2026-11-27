"""Run with:  python -m unittest discover -s tests -v"""
import importlib.util
import os
import random
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "problems")


def load(folder):
    path = os.path.join(ROOT, folder, "solution.py")
    spec = importlib.util.spec_from_file_location("sol_" + folder.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


p1 = load("01-max-product-of-three")
p2 = load("02-triangle-triplets")
p3 = load("03-balanced-string")
p4 = load("04-birthday-cake-candles")
p5 = load("05-diagonal-difference")
p6 = load("06-wiggle-sort")
p7 = load("07-kth-element-two-sorted-arrays")
p8 = load("08-dominator")
p9 = load("09-distinct-values-stream")
p10 = load("10-median-two-sorted-arrays")

random.seed(7)


class TestMaxProduct(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p1.max_product_of_three([1, 2, 3]), 6)
        self.assertEqual(p1.max_product_of_three([1, 2, 3, 4]), 24)
        self.assertEqual(p1.max_product_of_three([-3, 1, 2, -2, 5, 6]), 60)

    def test_two_negatives(self):
        self.assertEqual(p1.max_product_of_three([-10, -10, 1, 3, 2]), 300)
        self.assertEqual(p1.max_product_of_three([-5, -4, -3]), -60)

    def test_matches_sorted_reference(self):
        for _ in range(500):
            a = [random.randint(-20, 20) for _ in range(random.randint(3, 12))]
            self.assertEqual(p1.max_product_of_three(a), p1.max_product_of_three_sorted(a), a)

    def test_too_short(self):
        with self.assertRaises(ValueError):
            p1.max_product_of_three([1, 2])


class TestTriangle(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p2.count_triangular_triplets([10, 50, 1], return_triplets=True), (0, []))
        self.assertEqual(p2.count_triangular_triplets([10, 2, 5, 1, 8, 20]), 1)
        self.assertEqual(p2.count_triangular_triplets([10, 2, 5, 1, 8, 20], return_triplets=True), (1, [(10, 5, 8)]))
        self.assertEqual(p2.has_triangular_triplet([10, 2, 5, 1, 8, 20]), 1)
        self.assertEqual(p2.has_triangular_triplet([10, 50, 1]), 0)

    def test_range(self):
        A = [10, 2, 5, 1, 8, 20]
        self.assertEqual(p2.count_triangular_triplets(A, 0, 3), 0)
        self.assertEqual(p2.count_triangular_triplets(A, 0, 4), 1)
        self.assertEqual(p2.count_triangular_triplets(A, 1, 5), 0)

    def test_fast_matches_slow(self):
        for _ in range(300):
            a = [random.randint(-3, 12) for _ in range(random.randint(0, 10))]
            self.assertEqual(p2.count_triangular_triplets(a), p2.count_triangular_triplets_fast(a), a)
            self.assertEqual(p2.has_triangular_triplet(a), 1 if p2.count_triangular_triplets(a) else 0, a)


class TestBalanced(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p3.longest_balanced_substring("cabbacc")[0], 4)
        self.assertEqual(p3.longest_balanced_substring("abababa")[0], 6)
        self.assertEqual(p3.longest_balanced_substring("aaaaaaa")[0], 0)
        self.assertEqual(p3.longest_balanced_substring("cabbacc")[1], "abba")

    def test_pair_of_single_letters_is_balanced(self):
        self.assertEqual(p3.longest_balanced_substring("ab")[0], 2)
        self.assertEqual(p3.longest_balanced_substring("")[0], 0)

    def test_matches_bruteforce(self):
        for _ in range(400):
            s = "".join(random.choice("abc") for _ in range(random.randint(0, 14)))
            length, sub = p3.longest_balanced_substring(s)
            self.assertEqual(length, p3.longest_balanced_bruteforce(s), s)
            if length:
                self.assertTrue(p3.is_balanced(sub) and sub in s)


class TestCandles(unittest.TestCase):
    def test_spec_example(self):
        self.assertEqual(p4.birthday_cake_candles([4, 4, 1, 3]), (4, 2, False))

    def test_symmetric(self):
        self.assertEqual(p4.birthday_cake_candles([4, 1, 4]), (4, 2, True))
        self.assertEqual(p4.birthday_cake_candles([1, 5, 1]), (5, 1, True))
        self.assertEqual(p4.birthday_cake_candles([5, 1, 1, 5]), (5, 2, True))

    def test_make_symmetric(self):
        for arr in ([4, 4, 1, 3], [1, 2, 3, 3, 1], [7, 7, 7, 2, 1]):
            fixed = p4.make_symmetric(arr)
            self.assertEqual(sorted(fixed), sorted(arr))
            self.assertTrue(p4.birthday_cake_candles(fixed)[2], fixed)
        self.assertIsNone(p4.make_symmetric([5, 1]))


class TestDiagonal(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p5.diagonal_difference([[1, 2, 3], [4, 5, 6], [9, 8, 9]]), (2, False))
        self.assertEqual(p5.diagonal_difference([[11, 2, 4], [4, 5, 6], [10, 8, -12]]), (15, False))
        self.assertEqual(p5.diagonal_difference([[1, 0, 1], [0, 1, 0], [1, 0, 1]]), (0, True))
        self.assertEqual(p5.diagonal_difference([[7]]), (0, True))


class TestWiggle(unittest.TestCase):
    def test_examples(self):
        for arr in ([1, 5, 1, 1, 6, 4], [1, 3, 2, 2, 3, 1]):
            out = p6.wiggle_sort(arr)
            self.assertTrue(p6.is_wiggle(out), out)
            self.assertEqual(sorted(out), sorted(arr))

    def test_odd_length_keeps_all_elements(self):
        out = p6.wiggle_sort([1, 2, 3])
        self.assertEqual(sorted(out), [1, 2, 3])
        self.assertTrue(p6.is_wiggle(out))

    def test_random_distinct(self):
        for _ in range(300):
            arr = random.sample(range(100), random.randint(1, 15))
            out = p6.wiggle_sort(arr)
            self.assertTrue(p6.is_wiggle(out), (arr, out))
            self.assertEqual(sorted(out), sorted(arr))


class TestKth(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p7.kth_by_merge([2, 3, 6, 7, 9], [1, 4, 8, 10], 5), 6)
        self.assertEqual(p7.kth_binary_search([2, 3, 6, 7, 9], [1, 4, 8, 10], 5), 6)
        a, b = [100, 112, 256, 349, 770], [72, 86, 113, 119, 265, 445, 892]
        self.assertEqual(p7.kth_by_merge(a, b, 7), 256)
        self.assertEqual(p7.kth_binary_search(a, b, 7), 256)

    def test_random(self):
        for _ in range(500):
            a = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 8)))
            b = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 8)))
            if not a and not b:
                continue
            k = random.randint(1, len(a) + len(b))
            expected = sorted(a + b)[k - 1]
            self.assertEqual(p7.kth_by_merge(a, b, k), expected)
            self.assertEqual(p7.kth_binary_search(a, b, k), expected, (a, b, k))

    def test_bad_k(self):
        with self.assertRaises(ValueError):
            p7.kth_by_merge([1], [2], 3)


class TestDominator(unittest.TestCase):
    def test_example(self):
        A = [3, 4, 3, 2, 3, -1, 3, 3]
        self.assertEqual(p8.dominator_indices(A), [0, 2, 4, 6, 7])
        self.assertIn(p8.dominator_index(A), [0, 2, 4, 6, 7])

    def test_none_and_empty(self):
        self.assertEqual(p8.dominator_index([1, 2, 3, 4]), -1)
        self.assertEqual(p8.dominator_index([1, 1, 2, 2]), -1)
        self.assertEqual(p8.dominator_index([]), -1)
        self.assertEqual(p8.dominator_indices([]), [])

    def test_matches_bruteforce(self):
        for _ in range(500):
            a = [random.randint(0, 3) for _ in range(random.randint(0, 11))]
            self.assertEqual(p8.dominator_indices(a), p8.dominator_bruteforce(a), a)


class TestDistinct(unittest.TestCase):
    def test_example(self):
        A = [2, 1, 1, 2, 3, 1]
        self.assertEqual(p9.count_distinct_stream(iter(A)), 3)
        self.assertEqual(p9.count_distinct_stream_set(iter(A)), 3)

    def test_edges(self):
        self.assertEqual(p9.count_distinct_stream([]), 0)
        self.assertEqual(p9.count_distinct_stream([5, 5, 5, 5]), 1)
        self.assertEqual(p9.count_distinct_stream([-1_000_000, 1_000_000, 0]), 3)
        with self.assertRaises(ValueError):
            p9.count_distinct_stream([1_000_001])

    def test_generator_100k(self):
        gen = (random.randint(-1_000_000, 1_000_000) for _ in range(100_000))
        vals = list(gen)
        self.assertEqual(p9.count_distinct_stream(v for v in vals), len(set(vals)))


class TestMedian(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(p10.median_by_merge([1, 3], [2]), 2)
        self.assertEqual(p10.median_by_merge([1, 2], [3, 4]), 2.5)
        self.assertEqual(p10.median_binary_search([1, 3], [2]), 2)
        self.assertEqual(p10.median_binary_search([1, 2], [3, 4]), 2.5)
        self.assertEqual(p10.median_binary_search([], [1]), 1)
        self.assertEqual(p10.median_binary_search([5], []), 5)
        self.assertEqual(p10.median_binary_search([1, 2, 3], [4, 5, 6]), 3.5)

    def test_random(self):
        for _ in range(500):
            a = sorted(random.randint(-30, 30) for _ in range(random.randint(0, 9)))
            b = sorted(random.randint(-30, 30) for _ in range(random.randint(0, 9)))
            if not a and not b:
                continue
            self.assertEqual(p10.median_binary_search(a, b), p10.median_by_merge(a, b), (a, b))


if __name__ == "__main__":
    unittest.main()
