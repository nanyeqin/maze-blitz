import sys, os

def solve():
    in_dir = "/input"
    out_dir = "/output"
    data = None
    in_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    if names:
        in_path = os.path.join(in_dir, names[0])
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    toks = data.split()
    if not toks:
        return
    it = iter(toks)
    t = int(next(it))
    out_lines = []
    for _ in range(t):
        r = int(next(it)); c = int(next(it))
        rows = [next(it) for _ in range(r)]
        out_lines.append(str(solve_maze(rows, r, c)))
    out = ("\n".join(out_lines) + "\n").encode()
    if names:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, os.path.splitext(names[0])[0] + ".out")
        with open(out_path, "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(out)

def solve_maze(rows, R, C):
    W = C + 2
    # padded grid: '#' border, rows joined
    grid = bytearray(b"#" * (W * (R + 2)))
    for i, row in enumerate(rows):
        base = (i + 1) * W + 1
        grid[base:base + C] = row
    g = bytes(grid)
    s = g.find(b"S")
    e = g.find(b"E")
    if s == e:
        return -1
    # quick check: adjacent?
    # bidirectional BFS, expand smaller-depth side first
    n = len(g)
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    qf = [s]
    qb = [e]
    qf_append = qf.append
    qb_append = qb.append
    hf = 0
    hb = 0
    dfs = 0  # depth of qf frontier
    dbs = 0
    # neighbour offsets
    while hf < len(qf) and hb < len(qb):
        # Expand the side whose current frontier is smaller: fewer nodes to
        # visit next, so the two searches meet sooner. Whole layers are still
        # expanded, so the first meeting stays the shortest path: any S-E path
        # must cross from one visited set to the other, and the meeting layer
        # pair is minimal for the layer just expanded.
        if len(qf) - hf <= len(qb) - hb:
            # expand forward one layer
            end = len(qf)
            nd = dfs + 1
            while hf < end:
                u = qf[hf]; hf += 1
                for v in (u - 1, u + 1, u - W, u + W):
                    if g[v] != 35 and ds[v] < 0:
                        if de[v] >= 0:
                            return nd + de[v]
                        ds[v] = nd
                        qf_append(v)
            dfs = nd
        else:
            end = len(qb)
            nd = dbs + 1
            while hb < end:
                u = qb[hb]; hb += 1
                for v in (u - 1, u + 1, u - W, u + W):
                    if g[v] != 35 and de[v] < 0:
                        if ds[v] >= 0:
                            return nd + ds[v]
                        de[v] = nd
                        qb_append(v)
            dbs = nd
    return -1

solve()
