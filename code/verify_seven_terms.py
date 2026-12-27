"""Checks runs of seven terms: n, n + p, ..., n + 6p all have digit product p, and n - p, n + 7p do not.
Also checks the core it comes from and that writing ones in front keeps the property.
Plain integer arithmetic, no dependency. Usage: python3 verify_seven_terms.py"""


def digit_product(n):
    p = 1
    for c in str(n):
        p *= int(c)
    return p


s = 736220301950602607519802064896          # step of the core, t = 30 digits
B = 4517232625412376936856327398955         # start of the core
Q = 8063672485478400000                     # common digit product of the core
assert s == 2**48 * 3**27 * 7**3 and len(str(s)) == 30
assert [digit_product(B + i * s) for i in range(8)] == [Q] * 7 + [digit_product(B + 7 * s)] != [Q] * 8

n = int("2" + "8" * 11 + "9" + str(B) + "9" * 5)
p = s * 10**5
assert n == 2888888888889451723262541237693685632739895599999 and len(str(n)) == 49
assert p == 73622030195060260751980206489600000 == 2**53 * 3**27 * 5**5 * 7**3
assert [digit_product(n + i * p) == p for i in range(-1, 8)] == [False] + [True] * 7 + [False]
B2 = 4517232627412376936856325398955        # second core of the same step: two digits exchanged
n2 = int("2" + "8" * 11 + "9" + str(B2) + "9" * 5)
assert [digit_product(n2 + i * p) == p for i in range(-1, 8)] == [False] + [True] * 7 + [False] and n < n2
for m in range(1, 21):
    assert all(digit_product(int("1" * m + str(n)) + i * p) == p for i in range(7))

# Third core (step 2^44 3^25 7^5), found later: it gives the least start known, 46 digits.
s3 = 250519408302635609503265980416
B3 = 2692839931678715536226581992467
Q3 = 34835065137266688000
assert s3 == 2**44 * 3**25 * 7**5 and len(str(s3)) == 30
assert [digit_product(B3 + i * s3) for i in range(7)] == [Q3] * 7 and digit_product(B3 + 7 * s3) != Q3
assert 10**3 * s3 % Q3 == 0 and 10**3 * s3 // Q3 == 2**26 * 3**7 * 7**2 == digit_product(267788888888999)
n3 = int("267788888888" + str(B3) + "999")
p3 = s3 * 10**3
assert n3 == 2677888888882692839931678715536226581992467999 and len(str(n3)) == 46
assert p3 == 250519408302635609503265980416000 == 2**47 * 3**25 * 5**3 * 7**5
assert [digit_product(n3 + i * p3) == p3 for i in range(-1, 8)] == [False] + [True] * 7 + [False]
for m in range(1, 21):
    assert all(digit_product(int("1" * m + str(n3)) + i * p3) == p3 for i in range(7))

# Fourth core (step 2^25 3^33 7^7), found on 26 December 2026: it gives the least start known, 45 digits.
s4 = 153616397964107550551596597248
B4 = 6524662783935131661136378977875
Q4 = 15804798071537664000
assert s4 == 2**25 * 3**33 * 7**7 and len(str(s4)) == 30
assert [digit_product(B4 + i * s4) for i in range(7)] == [Q4] * 7 and digit_product(B4 + 7 * s4) != Q4
assert 10**3 * s4 % Q4 == 0 and 10**3 * s4 // Q4 == 2**9 * 3**18 * 7**2 == digit_product(77888999999999)
n4 = int("77888999999" + str(B4) + "999")
p4 = s4 * 10**3
assert n4 == 778889999996524662783935131661136378977875999 and len(str(n4)) == 45
assert p4 == 153616397964107550551596597248000 == 2**28 * 3**33 * 5**3 * 7**7
assert [digit_product(n4 + i * p4) == p4 for i in range(-1, 8)] == [False] + [True] * 7 + [False]
for m in range(1, 21):
    assert all(digit_product(int("1" * m + str(n4)) + i * p4) == p4 for i in range(7))
for i in range(7):
    print(i + 1, n4 + i * p4)
print("p =", p4, "OK (and the runs of 46 and 49 digits)")
