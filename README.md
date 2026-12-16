# Cyclic prefix certificates

Given an integer stream and a positive modulus, find the first prefix whose
two-term sums cover the whole cyclic alphabet. The result includes the
earliest pair of positions for every reached residue, ordered first by
arrival of the second item and then by index of the first item. When the
input ends too early, missing entries are `None`.

By default the same position can be used twice. With `distinct=True` two
different positions are required; repeating a value is allowed.

    >>> from cyclic_prefix import cover_prefix
    >>> report = cover_prefix(5, [0, 1, 2, 6])
    >>> report.complete, report.used, report.first_pairs[3]
    (True, 3, (1, 2))
    >>> cover_prefix(3, [0, 1], distinct=True).first_pairs
    (None, (0, 1), None)

Implementation: rotate a bit mask of observed residues after each arrival.
Each reached residue is recorded only once. Working storage includes two
m-bit masks and O(m) positions for modulus m. Choose an alphabet size that
fits in memory. An infinite stream omitting some sums may not terminate.

Python 3.10+, standard library only. Tests:
`python -m unittest` and `python -m doctest README.md cyclic_prefix.py`.
