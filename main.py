#!/usr/bin/env python3
"""pi(N) via Lucy_Hedgehog's S1 combinatorial prime counting (O(N^3/4)).
Reads N from /input/<id>.in (only file in /input), writes pi(N) to /output/<id>.out.
Pure standard library; computed at run time; no lookup tables."""
import math
import os


def prime_count(n: int) -> int:
    if n < 2:
        return 0
    r = math.isqrt(n)
    # S[v] for v = n//1..n//r and v = r..1
    V = [n // i for i in range(1, r + 1)]
    V += list(range(V[-1] - 1, 0, -1))
    S = {v: v - 1 for v in V}
    small = [0, 0] + [1] * (r - 1)  # small[v] = 1 if v is prime (v <= r)
    for p in range(2, r + 1):
        if not small[p]:
            continue
        # remove composites from small sieve
        step = p
        start = p * p
        small[start::step] = [0] * len(range(start, r + 1, step))
        if p * p > n:
            break
        sp = S[p - 1]  # count of primes < p
        p2 = p * p
        for v in V:
            if v < p2:
                break
            S[v] -= S[v // p] - sp
    return S[n]


def main() -> None:
    in_dir = "/input"
    files = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    name = files[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        n = int(fh.read().split()[0])
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(prime_count(n)) + "\n")


if __name__ == "__main__":
    main()
