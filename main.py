import sys
import os


def solve(data):
    # Header peek: trivial cases without parsing the whole input.
    nl = data.find(b'\n')
    head = data[:nl].split() if nl >= 0 else data.split()
    n = int(head[0])
    if n == 1:
        return 0
    m = int(head[1])
    if m < n - 1:
        return -1
    it = list(map(int, data.split()))
    us = it[2::3]
    vs = it[3::3]
    ws = it[4::3]
    order = sorted(range(m), key=ws.__getitem__)
    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1
    P = parent
    R = rank
    U = us
    V = vs
    W = ws
    for i in order:
        u = U[i]
        v = V[i]
        if u == v:
            continue  # self-loop can never join two components
        ru = u
        while P[ru] != ru:
            P[ru] = P[P[ru]]
            ru = P[ru]
        rv = v
        while P[rv] != rv:
            P[rv] = P[P[rv]]
            rv = P[rv]
        if ru != rv:
            if R[ru] < R[rv]:
                ru, rv = rv, ru
            P[rv] = ru
            if R[ru] == R[rv]:
                R[ru] += 1
            total += W[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(str(solve(data)) + '\n')
        return
    names = [f for f in os.listdir('/input') if f.endswith('.in')]
    name = names[0]
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write(str(solve(data)) + '\n')


if __name__ == '__main__':
    main()
