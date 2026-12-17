import os

HASH = 35  # ord('#')


def solve_maze(block):
    # block: bytes of one maze, lines joined by b'\n' (no trailing newline)
    lines = block.split(b'\n')
    R = len(lines)
    C = len(lines[0])
    # Fast path: no walls at all -> Manhattan distance.
    if block.count(b'#') == 0:
        sp = block.find(b'S')
        ep = block.find(b'E')
        sr, sc = divmod(sp, C + 1)
        er, ec = divmod(ep, C + 1)
        d = sr - er
        if d < 0:
            d = -d
        e = sc - ec
        if e < 0:
            e = -e
        return d + e
    W = C + 2
    # Flat byte grid padded with a '#' border so moves never wrap or leave.
    grid = bytearray(b'#' * (W * (R + 2)))
    for r in range(R):
        grid[(r + 1) * W + 1:(r + 1) * W + 1 + C] = lines[r]
    sp = block.find(b'S')
    ep = block.find(b'E')
    sr, sc = divmod(sp, C + 1)
    er, ec = divmod(ep, C + 1)
    s = (sr + 1) * W + sc + 1
    t = (er + 1) * W + ec + 1
    # Bidirectional BFS, level by level, expanding the smaller frontier.
    seen = bytearray(len(grid))
    seen[s] = 1
    seen[t] = 2
    fs = [s]
    fe = [t]
    ds = 0
    de = 0
    g = grid
    v = seen
    H = HASH
    while fs and fe:
        if len(fs) <= len(fe):
            nxt = []
            ap = nxt.append
            ds += 1
            for p in fs:
                q = p - 1
                if g[q] != H and v[q] == 0:
                    v[q] = 1
                    ap(q)
                elif v[q] == 2:
                    return ds + de
                q = p + 1
                if g[q] != H and v[q] == 0:
                    v[q] = 1
                    ap(q)
                elif v[q] == 2:
                    return ds + de
                q = p - W
                if g[q] != H and v[q] == 0:
                    v[q] = 1
                    ap(q)
                elif v[q] == 2:
                    return ds + de
                q = p + W
                if g[q] != H and v[q] == 0:
                    v[q] = 1
                    ap(q)
                elif v[q] == 2:
                    return ds + de
            fs = nxt
        else:
            nxt = []
            ap = nxt.append
            de += 1
            for p in fe:
                q = p - 1
                if g[q] != H and v[q] == 0:
                    v[q] = 2
                    ap(q)
                elif v[q] == 1:
                    return ds + de
                q = p + 1
                if g[q] != H and v[q] == 0:
                    v[q] = 2
                    ap(q)
                elif v[q] == 1:
                    return ds + de
                q = p - W
                if g[q] != H and v[q] == 0:
                    v[q] = 2
                    ap(q)
                elif v[q] == 1:
                    return ds + de
                q = p + W
                if g[q] != H and v[q] == 0:
                    v[q] = 2
                    ap(q)
                elif v[q] == 1:
                    return ds + de
            fe = nxt
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    out = []
    for block in data.split(b'\n\n'):
        out.append(str(solve_maze(block)))
    stem = name[:-3] if name.endswith('.in') else name
    with open(os.path.join(out_dir, stem + '.out'), 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


main()
