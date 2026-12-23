"""Exact sample checks for the hook criterion and the KP residue."""
from itertools import combinations
import sympy as S

# Compare the box product with every term of the hook determinant.
from itertools import permutations
count = terms = 0
for rank in range(1, 4):
    for arms in combinations(range(2, -1, -1), rank):
        for legs in combinations(range(2, -1, -1), rank):
            boxes = set()
            for i, (a, b) in enumerate(zip(arms, legs)):
                boxes.update((i, j) for j in range(i, i + a + 1))
                boxes.update((j, i) for j in range(i + 1, i + b + 1))
            contents = sorted(j - i for i, j in boxes)
            for p in permutations(legs):
                assert contents == sorted(k for a, b in zip(arms, p) for k in range(-b, a + 1))
                terms += 1
            count += 1
print(count, 'nonempty shapes in a 3 by 3 square,', terms, 'determinant terms')

# A general normalized Schur expansion in the 2 by 2 square.
# p_j = j*t_j. The empty coefficient is 1 and the hooks are A,B,C,D.
A, B, C, D, F, u = S.symbols('A B C D F u')
t, s = S.symbols('t1:5'), S.symbols('s1:5')
def complete(v):
    h = [S.Integer(1)]
    for n in range(1, 5):
        h.append(S.expand(sum(j * v[j - 1] * h[n-j] for j in range(1, n+1))/n))
    return h

def tau(v):
    _, x, y, z, _ = complete(v)
    return 1+A*x+B*y+C*(x*x-y)+D*(x*y-z)+F*(y*y-x*z)

left = tau([x-u**j/j for j, x in enumerate(t, 1)])
right = tau([x+u**j/j for j, x in enumerate(s, 1)])
product = S.Poly(left*right, u)
assert product.degree() == 4
expansion = complete([x-y for x, y in zip(t, s)])
residue = S.expand(sum(product.nth(j)*expansion[j-1] for j in range(1,5)))
assert residue.subs({A:1,B:0,C:0,D:0,F:0}) == 0
assert S.expand(residue.subs(F,A*D-B*C)) == 0
assert S.expand(residue.coeff(F)) != 0
print('2 by 2 square, residue =', S.factor(residue))

# Compute the five character sums by enumerating permutations.
from math import factorial

def cycle_type(p):
    unseen = set(range(len(p)))
    lengths = []
    while unseen:
        start = unseen.pop()
        j = p[start]
        length = 1
        while j != start:
            unseen.remove(j)
            j = p[j]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))

def pairing(i, j, k, l):
    return frozenset((frozenset((i, j)), frozenset((k, l))))

pairings = [pairing(0, 1, 2, 3), pairing(0, 2, 1, 3), pairing(0, 3, 1, 2)]
def average(n, character):
    total = 0
    for p in permutations(range(n)):
        label = ''.join(map(str, cycle_type(p)))
        total += character(p) * S.Symbol('a' + label)
    return S.expand(total / factorial(n))

b1 = average(1, lambda p: 1)
b2 = average(2, lambda p: 1)
b11 = average(2, lambda p: 1 if p[0] == 0 else -1)
b21 = average(3, lambda p: sum(i == j for i, j in enumerate(p))-1)
b22 = average(4, lambda p: sum(pairing(*(p[j] for j in order)) == match
                              for order, match in zip(((0,1,2,3), (0,2,1,3), (0,3,1,2)), pairings))-1)
a1, a11, a2, a111, a3, a1111, a22, a31 = S.symbols('a1 a11 a2 a111 a3 a1111 a22 a31')
defect = a1111 + 3*a22 - 4*a31 - 4*a1*(a111-a3) + 3*(a11**2-a2**2)
assert S.expand(12*(b22-b21*b1+b2*b11)-defect) == 0
# For r_0=1, r_1=r_{-1}=3/4 apply the weights to the actual residue.
w = S.Rational(3,4)
assert S.expand(residue.subs({A:b1, B:w*b2, C:w*b11, D:w**2*b21, F:w**2*b22})
                - w**2*defect*residue.coeff(F)/12) == 0
print('Equation (5) agrees with the permutation sums and the weighted residue.')
