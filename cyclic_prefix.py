"""Earliest additive-prefix witnesses on a cyclic integer alphabet."""
from collections.abc import Iterable
from typing import NamedTuple

class Coverage(NamedTuple):
    """Positions are zero-based; a None entry means the residue is absent."""
    used: int
    first_pairs: tuple[tuple[int, int] | None, ...]

    @property
    def complete(self) -> bool:
        return None not in self.first_pairs

    @property
    def reached(self) -> int:
        return len(self.first_pairs) - self.first_pairs.count(None)

def cover_prefix(modulus: int, entries: Iterable[int], *, distinct: bool = False) -> Coverage:
    """Stop at the first prefix whose two-term sums cover every residue.

    With distinct=True a pair must use different positions. Equal values at
    different positions still count. When unattainable the input is exhausted.

    >>> cover_prefix(4, [0, 1, 3, 99])
    Coverage(used=3, first_pairs=((0, 0), (0, 1), (1, 1), (0, 2)))
    >>> cover_prefix(2, [2, 4, 1], distinct=True)
    Coverage(used=3, first_pairs=((0, 1), (0, 2)))
    """
    if not isinstance(modulus, int) or isinstance(modulus, bool) or modulus < 1:
        raise ValueError("modulus must be a positive integer")
    first = {}
    pairs = [None] * modulus
    occupied = 0
    pending = (1 << modulus) - 1
    used = 0
    for j, value in enumerate(entries):
        used += 1
        residue = value % modulus
        if not distinct:
            if residue in first:
                continue
            first[residue] = j
            occupied |= 1 << residue
        gained = pending & ((occupied << residue) | (occupied >> (modulus - residue)))
        pending ^= gained
        while gained:
            low = gained & -gained
            t = low.bit_length() - 1
            gained ^= low
            pairs[t] = first[(t - residue) % modulus], j
        if pending == 0:
            break
        if distinct and residue not in first:
            first[residue] = j
            occupied |= 1 << residue
    return Coverage(used, tuple(pairs))
