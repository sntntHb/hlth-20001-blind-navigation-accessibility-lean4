import random
from fractions import Fraction
rng = random.Random(20001)
for _ in range(5000):
    m1 = Fraction(rng.randint(1, 50), 100); m2 = Fraction(rng.randint(1, 50), 100)
    assert m1 * m2 < m1 and m1 * m2 < m2
    v = Fraction(rng.randint(5, 20), 10); D = Fraction(rng.randint(10, 100), 10)
    t2 = Fraction(rng.randint(1, 10), 10); t1 = t2 + Fraction(rng.randint(1, 10), 10)
    assert (v * t1 < D) == (t1 < D / v) and (D - v * t2) - (D - v * t1) == v * (t1 - t2) > 0
assert Fraction(1, 10) * Fraction(1, 5) == Fraction(1, 50) < Fraction(1, 10)
print("HLTH-20001 VERIFY_ALL_PASS (5000 trials)")
