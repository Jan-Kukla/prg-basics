'''
1. Download your programs from Moodle.
1. Put this grading program in a folder with your programs.
1. Run this grading program.
1. Read your test results from results.txt file.
'''

import sys
import unittest


class Test(unittest.TestCase):
    def test_p1(self):
        import p1
        # Sample examples
        self.assertEqual(p1.f(4), True)
        self.assertEqual(p1.f(7), False)
        self.assertEqual(p1.f(-2), False)
        # Boundary and edge cases
        self.assertEqual(p1.f(0), True)
        self.assertEqual(p1.f(-4), False)
        self.assertEqual(p1.f(1), False)
        self.assertEqual(p1.f(1000000), True)

    def test_p2(self):
        import p2
        # Sample examples
        self.assertEqual(p2.f([7, 4, 9]), 5)
        self.assertEqual(p2.f([2, 12, 8]), 10)
        self.assertEqual(p2.f([-5, 10, 0]), 15)
        # Boundary and edge cases
        self.assertEqual(p2.f([42]), 0)
        self.assertEqual(p2.f([-10, -3, -25]), 22)
        self.assertEqual(p2.f([5, 5, 5]), 0)
        self.assertEqual(p2.f([1.5, 4.25, 0.5]), 3.75)

    def test_p3(self):
        import p3
        # Sample examples
        self.assertEqual(p3.f(4), "1234")
        self.assertEqual(p3.f(11), "1234567891011")
        self.assertEqual(p3.f(0), "")
        # Boundary and edge cases
        self.assertEqual(p3.f(1), "1")
        self.assertEqual(p3.f(-1), "")
        self.assertEqual(p3.f(-10), "")
        self.assertEqual(p3.f(9), "123456789")

    def test_p4(self):
        import p4
        # Sample examples
        self.assertEqual(p4.f({"apple": 3, "banana": 5, "orange": 2}), 10)
        self.assertEqual(p4.f({"pen": 4, "book": 6}), 10)
        self.assertEqual(p4.f({}), 0)
        # Boundary and edge cases
        self.assertEqual(p4.f({"item": 0}), 0)
        self.assertEqual(p4.f({"a": -5, "b": 12}), 7)
        self.assertEqual(p4.f({"single": 1}), 1)
        self.assertEqual(p4.f({"x": 100, "y": 250, "z": 50}), 400)

    def test_p5(self):
        import p5
        # Sample examples
        self.assertEqual(p5.f("You never get a second chance to make a first impression", "e"), 7)
        self.assertEqual(p5.f("Programming in Python", "p"), 2)
        self.assertEqual(p5.f("Banana", "a"), 3)
        # Boundary and edge cases
        self.assertEqual(p5.f("", "a"), 0)
        self.assertEqual(p5.f("AAAAaaaa", "A"), 8)
        self.assertEqual(p5.f("12345!@#", "x"), 0)
        self.assertEqual(p5.f("eEeE", "E"), 4)

    def test_p6(self):
        import p6
        # Sample examples
        self.assertEqual(p6.f({"python", "coding", "music"}, {"coding", "games", "python"}), ["coding", "python"])
        self.assertEqual(p6.f(set("abcde"), set("cdefg")), ["c", "d", "e"])
        self.assertEqual(p6.f({"a", "b"}, {"c", "d"}), [])
        # Boundary and edge cases
        self.assertEqual(p6.f(set(), set()), [])
        self.assertEqual(p6.f(set(), {"x", "y"}), [])
        self.assertEqual(p6.f({"z", "a", "m"}, {"z", "a", "m"}), ["a", "m", "z"])
        self.assertEqual(p6.f({10, 2, 1}, {1, 10, 5}), [1, 10])

    def test_p7(self):
        import p7
        # Sample examples
        self.assertEqual(p7.f([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 15)
        self.assertEqual(p7.f([[10, -2], [3, 4]]), 14)
        self.assertEqual(p7.f([[2, 0, 0, 1], [1, 5, 2, 0], [0, 3, -1, 4], [2, 1, 0, 6]]), 12)
        # Boundary and edge cases
        self.assertEqual(p7.f([[-7]]), -7)
        self.assertEqual(p7.f([[0, 0], [0, 0]]), 0)
        self.assertEqual(p7.f([[-5, 1, 2], [3, -10, 4], [5, 6, 15]]), 0)
        self.assertEqual(p7.f([[100, 200], [300, -100]]), 0)

    def test_p8(self):
        import p8
        # Sample examples
        self.assertEqual(p8.f("Meeting in 2024, project started in 1999, room 42, code 12345."), [2024, 1999])
        self.assertEqual(p8.f("No years here: 12 and 345."), [])
        self.assertEqual(p8.f("Years: 2020 and 2026!"), [2020, 2026])
        # Boundary and edge cases
        self.assertEqual(p8.f(""), [])
        self.assertEqual(p8.f("0000 and 9999"), [0, 9999])
        self.assertEqual(p8.f("Year2024 or a2025b"), [])
        self.assertEqual(p8.f("1990,1991;2000"), [1990, 1991, 2000])

    def test_p9(self):
        import p9
        # Sample examples
        self.assertEqual(p9.f("2 3 + 4 *"), 20)
        self.assertEqual(p9.f("1 2 + 3 4 + *"), 21)
        self.assertEqual(p9.f("5"), 5)
        # Boundary and edge cases
        self.assertEqual(p9.f("0 0 +"), 0)
        self.assertEqual(p9.f("0 10 *"), 0)
        self.assertEqual(p9.f("10 20 + 30 +"), 60)
        self.assertEqual(p9.f("7 8 * 2 +"), 58)

    def test_p10(self):
        import p10
        # Sample examples
        self.assertEqual(p10.f([2, 3, 2, 5, 8, 1, 9, 8]), 10)
        self.assertEqual(p10.f([4, 4, 4, 1, 2]), 4)
        self.assertEqual(p10.f([1, 2, 3]), 0)
        # Boundary and edge cases
        self.assertEqual(p10.f([]), 0)
        self.assertEqual(p10.f([-3, -3, 5, 5, 1]), 2)
        self.assertEqual(p10.f([0, 0, 7]), 0)
        self.assertEqual(p10.f([9, 9, 9, 9]), 9)


if __name__ == '__main__':
    sys.stderr = open('results.txt', 'w', encoding="utf-8")
    unittest.main(verbosity=2)
