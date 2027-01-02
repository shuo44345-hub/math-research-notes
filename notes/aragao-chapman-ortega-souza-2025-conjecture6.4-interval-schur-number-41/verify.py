"""Exact standard-library certificate for the four-color quarter-grid obstruction."""


def interval_mask(m, n):
    return (1 << (n + 1)) - (1 << m)


class Search:
    def __init__(self, m, n):
        self.U0 = interval_mask(m, n)
        self.reverse = [1 << (n - v) for v in range(n + 1)]
        self.double_half = [
            ((1 << (2 * v)) |
             ((1 << (v // 2)) if v % 2 == 0 else 0)) & self.U0
            for v in range(n + 1)
        ]
        self.n = n
        self.nodes = 0
        self.G = [0] * 4
        self.R = [0] * 4
        self.B = [0] * 4

    def put(self, c, v):
        g, r, b = self.G[c], self.R[c], self.B[c]
        bit = 1 << v
        assert not b & bit
        self.G[c] = g | bit
        self.R[c] = r | self.reverse[v]
        self.B[c] = (b | (g << v) | (g >> v)
                     | (r >> (self.n - v)) | self.double_half[v])
        return g, r, b

    def undo(self, c, previous):
        self.G[c], self.R[c], self.B[c] = previous

    def dfs(self, U, used, collect=None):
        self.nodes += 1
        if not U:
            if collect is not None:
                collect.append(tuple(self.G))
                return False  # enumerate every complete assignment
            return True

        b0, b1, b2, b3 = self.B
        if U & b0 & b1 & b2 & b3:
            return False
        # Choose a value with the fewest available colors, ties by value.
        S = U & ((b0 & b1 & b2) | (b0 & b1 & b3) |
                 (b0 & b2 & b3) | (b1 & b2 & b3))
        if not S:
            S = U & ((b0 & b1) | (b0 & b2) | (b0 & b3) |
                     (b1 & b2) | (b1 & b3) | (b2 & b3))
        if not S:
            S = U & (b0 | b1 | b2 | b3)
        if not S:
            S = U
        bit = S & -S
        v = bit.bit_length() - 1
        # Previously unused color labels are interchangeable.
        for c in range(min(4, used + 1)):
            if self.B[c] & bit:
                continue
            previous = self.put(c, v)
            ok = self.dfs(U ^ bit, max(used, c + 1), collect)
            self.undo(c, previous)
            if ok:
                return True
        return False

    def extend(self, anchor, scale):
        # Prescribe the entire (scaled) anchor, then search the other values.
        assert self.G == self.R == self.B == [0] * 4
        U = self.U0
        initial = []
        for c, mask in enumerate(anchor):
            while mask:
                bit = mask & -mask
                mask ^= bit
                v = scale * (bit.bit_length() - 1)
                bit_v = 1 << v
                assert U & bit_v
                initial.append((c, self.put(c, v)))
                U ^= bit_v
        result = self.dfs(U, 4)
        for c, previous in reversed(initial):
            self.undo(c, previous)
        assert self.G == self.R == self.B == [0] * 4
        return result


def check_coloring(m, n, parts, strong=False):
    flat = [x for part in parts for x in part]
    assert sorted(flat) == list(range(m, n + 1))
    assert len(parts) == 4
    for part in parts:
        S = set(part)
        for x in S:
            for y in S:  # includes x=y
                assert x + y not in S
                if strong:
                    assert x + y + 1 not in S


# The published strong integer lower certificate, giving [1,41).
lower = [
    [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37, 40],
    [2, 3, 11, 12, 20, 21, 29, 30, 38, 39],
    [5, 6, 8, 9, 32, 33, 35, 36],
    [14, 15, 17, 18, 23, 24, 26, 27],
]
check_coloring(1, 40, lower, strong=True)

# Ordinary (not strong) lower certificate for the half-grid integer problem.
half_lower = [
    [2, 3, 9, 10, 16, 17, 22, 23, 29, 30, 36, 37, 42, 43,
     48, 49, 55, 56, 62, 63, 68, 69, 75, 76, 82, 83],
    [4, 5, 6, 7, 18, 19, 20, 21, 34, 35, 50, 51, 64, 65, 66,
     67, 78, 79, 80, 81],
    [8, 11, 12, 13, 14, 15, 31, 32, 33, 52, 53, 54, 70, 71,
     72, 73, 74, 77],
    [24, 25, 26, 27, 28, 38, 39, 40, 41, 44, 45, 46, 47, 57,
     58, 59, 60, 61],
]
check_coloring(2, 83, half_lower)

anchors = []
S = Search(2, 82)
assert not S.dfs(S.U0, 0, anchors)
assert S.nodes == 10314604
assert len(anchors) == 10496
assert all(all(a) for a in anchors)
# Explicit distinctness of the partitions after ignoring color names.
assert len({tuple(sorted(a)) for a in anchors}) == len(anchors)
for a in anchors:
    parts = [[v for v in range(2, 83) if mask & (1 << v)]
             for mask in a]
    check_coloring(2, 82, parts)
print("Published strong coloring of [1,40]: PASS")
print("Normalized [2,82] anchors:", len(anchors))
print("Anchor enumeration recursive calls:", S.nodes)

Q = Search(4, 164)
for a in anchors:
    if Q.extend(a, 2):
        raise AssertionError("Unexpected coloring of quarter grid")
assert Q.nodes == 323013
print("Quarter-grid extension recursive calls:", Q.nodes)
print("Colorable [4,164] extensions: 0")
print("Exact real interval Schur number I(4) = 41")

H = Search(2, 84)
for a in anchors:
    if H.extend(a, 1):
        raise AssertionError("Unexpected coloring of half grid")
print("Half-grid extension recursive calls:", H.nodes)
print("Colorable [2,84] extensions: 0; [2,83] witness: PASS")
print("Exact ordinary integer endpoints D_4(2)=84, D_4(4)=164")
