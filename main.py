import os
from bisect import bisect_left


def solve_stream(data):
    """Layout-agnostic fallback: the whole input as one whitespace-separated token stream."""
    it = map(int, data.split())
    bl = bisect_left
    out = []
    ap_out = out.append
    for _ in range(next(it)):
        n = next(it)
        tails = [next(it)]
        ap = tails.append
        for _ in range(n - 1):
            x = next(it)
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
        raise SystemExit('no input file in ' + indir)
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
            v = list(map(int, lines[i].split(b' ')))
            n = v[0]
            if len(v) != n + 1 or n < 1:
                ok = False
                break
            tails = [v[1]]
            ap = tails.append
            for x in v[2:]:
                if x > tails[-1]:
                    ap(x)
                else:
                    tails[bl(tails, x)] = x
            ap_out(len(tails))
        if not ok:
            out = None
    if out is None:
        out = solve_stream(data)

    with open(os.path.join(outdir, name + '.out'), 'w') as fh:
        fh.write('\n'.join(map(str, out)))
        fh.write('\n')


main()
