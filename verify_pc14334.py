"""Offline exact checks for the successive-cut argument. Run python3 -I -B."""
from fractions import Fraction as F
from itertools import product
from random import Random


def require(test, name):
    if not test:
        raise AssertionError(name)


def sign(x):
    return 1 - 2 * (x.bit_count() % 2)


def steane():
    # The columns are the seven nonzero binary triples.
    def syn(x):
        s = 0
        for j in range(7):
            if x & (1 << j):
                s ^= j + 1
        return s

    correct = [0] + [1 << j for j in range(7)]
    words = range(128)
    label = [(x ^ correct[syn(x)]).bit_count() % 2 for x in words]
    stabilizer = [sum(1 << j for j in range(7) if sign((j+1) & row) == -1)
                  for row in range(8)]
    require(all(syn(a) == 0 for a in stabilizer), "CSS commutation")
    for x in words:
        for a in stabilizer:
            require(label[x ^ a] == label[x], "coset property")
        if syn(x) == 0:
            for e in correct:
                require(label[x ^ e] == label[x], "bounded correction")

    # All matrix entries multiplied by 128. The corrected Kraus map, in the
    # physical computational basis, has columns sign(u_X & i) |D_Z(i)>/sqrt(8)
    # in the Z syndrome of i, and zero columns in other Z syndromes.
    fourier = [[sum(sign(a & diff) for a in words if label[a] == b)
                for diff in words] for b in range(2)]
    errors = 0
    for i, j, b in product(words, words, range(2)):
        same = syn(i) == syn(j)
        diff = i ^ j
        phases = sum(sign(u & diff) for u in correct)
        logical_phase = sign(b & (label[i] ^ label[j]))
        xentry = 8 * same * phases * logical_phase
        zentry = 16 * same * phases * (label[i] == label[j] == b)
        require(xentry == fourier[b][diff], "X matrix element")
        require(zentry == 128 * (i == j and label[i] == b), "Z matrix element")
        # Drop the X-syndrome phase correction. This must fail off the code.
        errors += 64 * same * logical_phase != fourier[b][diff]
    require(errors > 0, "missing-phase negative control")
    return errors


def path_flags():
    # A three-node basis-permutation example. Decoded fields at each node
    # are two message bits m and one check bit w, encoded as c and d by
    # scrambling all three bits. The example checks the oracle wire identity,
    # not cryptographic security. Bit 0 of each leaf message is the value.
    perm = (5, 2, 7, 1, 3, 6, 0, 4)
    inverse = [perm.index(i) for i in range(8)]

    def split(c, d):
        a = inverse[c + 2*d]
        return a % 4, a // 4

    def check(c, d, stored, hidden):
        m, w = split(c, d)
        return (stored if hidden else m), w

    total = errors = 0
    # All possible current opening registers after adaptive changes. A valid
    # initial opening encoded a two-bit message. Swap cases encode zero.
    for original, hidden, d, dl, dr, chosen in product(
            range(4), range(2), range(4), range(4), range(4), (1, 2, 3)):
        c = perm[0 if hidden else original] % 2
        m, w = check(c, d, original, hidden)
        a, va = split(m & 1, dl)
        b, vb = split(m >> 1, dr)
        ok = not (w or (chosen & 1 and va) or (chosen & 2 and vb))
        p = ((a if chosen & 1 else 0) ^ (b if chosen & 2 else 0)) & 1
        # Multiplexed outside operation obtains the original decoded message,
        # and tests remaining validity without touching c,d.
        def operation(message):
            parity = 0
            for j, op in enumerate((dl, dr)):
                if (chosen >> j) & 1:
                    val, invalid = split((message >> j) & 1, op)
                    if invalid:
                        return 0
                    parity ^= val & 1
            return parity

        oracle = 0 if w else operation(m)
        require(oracle == int(ok) * p, "restricted path flag")
        errors += operation(m) != oracle
        total += 1
    require(errors > 0, "missing validity gate negative control")
    return total, errors


def scores():
    rng = Random(14334)
    for trial in range(2048):
        tau = F(rng.randint(1, 100), 100)
        kappa = F(rng.randint(1, 100), 100)
        c = rng.randint(1, 25)
        r = -(-24*c // (tau * kappa))
        m = r + rng.randrange(10**6)
        cap = F(-(-m // r), m)
        require(cap <= tau/8 and cap*c <= kappa*tau/6, "rounding")
        nu = F(1, rng.randint(1, 10**8))
        bound = min(F(1, 1024), tau/100, kappa*tau/100, nu, F(1, 100*r))
        u = F(1, 1 << (int(1/bound) - 1).bit_length())
        if u > bound:
            u /= 2
        require(bound/2 < u <= bound, "precision")
        w = u**8
        require(6*u**15 + 9*u**12 <= 20*u**12, "score slack")
        require(20*u**12 + 2*w <= 3*w, "loss bound")
        require(3*w <= (2*u**4)**2, "gentle bound")
        require(3*w+2*u**4 <= 3*u**4, "cleaned loss")
        require(8*u**12+2*u**4 <= 3*u**4, "uncovered")
        require(3*u**4+4*u**12 <= 4*u**4, "missing inner")
        require(10*u**4 <= (tau/3 - tau/8)*u**3, "Markov")
        require(6*u**4 <= 6*u**3 * min(nu, kappa*tau/6), "far bound")
        require(14*u**3+24*u**4 <= 15*u**3, "adjacent edge")
        require((16 + 15*r)*u**3 < F(1, 4), "final contradiction")
        # Strict polynomial repair schedule
        T = -(-m // u**12)
        z = u**12 / (100*T)
        beta = 2*(z*z+z)+4*z
        require(T*(2*z+2*beta)+z*z < u**12, "repair error")
    require((16 + 15*100000000)*F(1, 1024)**3 >= F(1, 4),
            "precision independent of r negative control")
    return trial + 1


def main():
    css = steane()
    total, invalid = path_flags()
    n = scores()
    print(f"PASS 65536 CSS matrix entries, {total} path flags, {n} rational stress cases")
    print(f"Negative controls detected {css} CSS and {invalid} validity mismatches,"
          " and an invalid fixed precision.")


if __name__ == "__main__":
    main()
