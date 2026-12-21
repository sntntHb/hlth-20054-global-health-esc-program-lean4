import random
from fractions import Fraction
rng = random.Random(20054)
for _ in range(5000):
    e = Fraction(rng.randint(10, 70), 100); de = Fraction(rng.randint(1, 25), 100)
    a = Fraction(rng.randint(10, 70), 100); da = Fraction(rng.randint(1, 25), 100)
    assert (e + de) * (a + da) - e * a == e * da + a * de + de * da > e * da + a * de
    N = Fraction(rng.randint(50, 500), 1); r1 = Fraction(rng.randint(10, 60), 100); r2 = r1 + Fraction(rng.randint(1, 35), 100)
    assert (1 - r1) - (1 - r2) == r2 - r1 > 0 and N * r2 - N * r1 == N * (r2 - r1) > 0
assert (Fraction(3, 5) + Fraction(1, 5)) * (Fraction(2, 5) + Fraction(3, 10)) - Fraction(3, 5) * Fraction(2, 5) == Fraction(8, 25)
print("HLTH-20054 VERIFY_ALL_PASS (5000 trials)")
