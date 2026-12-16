"""LIS Blitz: fastest exact longest strictly increasing subsequence solver.

Reads  /input/<id>.in   (or $MAKEFUN_INPUT_DIR)
Writes /output/<id>.out (or $MAKEFUN_OUTPUT_DIR)

Input layout: line 1 is the number of sequences; then one line per sequence,
holding n followed by the n values separated by single spaces.

Algorithm
---------
Patience sorting: keep the strictly increasing array ``tails`` where
``tails[k]`` is the smallest possible tail of an increasing subsequence of
length k+1; the answer is ``len(tails)``.  Each value either extends the
array (when it is larger than the last tail) or replaces the first tail that
is not smaller than it (``bisect_left``).

What makes it fast in CPython 3.13
----------------------------------
* the whole input is read once, split into lines with one C-level
  ``bytes.split``, and every line is tokenised with ``split(b' ')``;
* the values are never materialised in a list: ``map(int, toks)`` is consumed
  directly by the patience loop, so parsing and solving share a single pass
  over the data and no intermediate list of integers is allocated;
* the hot loop is inlined in ``main`` with every name bound to a local
  (``bl``, ``ap``, ``nxt``) and keeps the cheap "append" branch in front of
  the binary search, which is what nearly sorted input hits almost always;
* no module other than ``os`` and ``bisect`` is imported, so start-up stays
  at the interpreter's own cost.
"""

import os
from bisect import bisect_left


def solve_stream(data):
    """Layout-agnostic fallback: the input as one whitespace token stream."""
    it = map(int, data.split())
    nxt = it.__next__
    bl = bisect_left
    out = []
    ap_out = out.append
    for _ in range(nxt()):
        n = nxt()
        tails = [nxt()]
        ap = tails.append
        for _ in range(n - 1):
            x = nxt()
            if x > tails[-1]:
                ap(x)
            else:
                tails[bl(tails, x)] = x
        ap_out(len(tails))
    return out


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = None
    for f in os.listdir(indir):
        if f.endswith('.in'):
            name = f[:-3]
            break
    if name is None:
        raise SystemExit('no .in file in ' + indir)

    with open(os.path.join(indir, name + '.in'), 'rb') as fh:
        data = fh.read()

    out = None
    lines = data.split(b'\n')
    try:
        nseq = int(lines[0])
    except ValueError:
        nseq = -1
    if 0 <= nseq <= len(lines) - 1:
        bl = bisect_left
        out = []
        ap_out = out.append
        ok = True
        for i in range(1, nseq + 1):
            toks = lines[i].split(b' ')
            try:
                n = int(toks[0])
            except (ValueError, IndexError):
                ok = False
                break
            if n < 1 or len(toks) != n + 1:
                ok = False
                break
            it = map(int, toks)
            nxt = it.__next__
            nxt()
            try:
                tails = [nxt()]
            except StopIteration:
                ok = False
                break
            ap = tails.append
            try:
                for x in it:
                    if x > tails[-1]:
                        ap(x)
                    else:
                        tails[bl(tails, x)] = x
            except ValueError:
                ok = False
                break
            ap_out(len(tails))
        if not ok:
            out = None
    if out is None:
        out = solve_stream(data)

    with open(os.path.join(outdir, name + '.out'), 'w') as fh:
        if out:
            fh.write('\n'.join(map(str, out)))
            fh.write('\n')


main()
