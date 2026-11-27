"""Reproduce the quadratic nonresidue pilot with Python 3.12+.

Run: python grh_pilot.py > grh_pilot_raw.csv
CSV includes every odd prime below 1,000,000. Summary goes to stderr.
This pilot measures Euler-criterion calls, without wall-clock benchmarking.
"""
import csv
import sys
from itertools import count
from math import isqrt
from statistics import mean, median, quantiles


def sieve(limit):
    flags = bytearray(b"\x01") * limit
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit - 1) + 1):
        if flags[p]:
            start = p * p
            flags[start::p] = b"\x00" * ((limit - 1 - start) // p + 1)
    return [p for p, prime in enumerate(flags) if prime]


def search(p, candidates):
    for calls, a in enumerate(candidates, 1):
        if pow(a, (p - 1) // 2, p) == p - 1:
            return a, calls
    raise ValueError(f"Exhausted candidates for p={p}")


def main():
    primes = sieve(1_000_000)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["p", "least_nonresidue", "integer_calls", "prime_calls"])
    groups = {"all": ([], []), "p=1 mod 120": ([], [])}
    largest = (0, 0)
    for p in primes[1:]:
        first, integer_calls = search(p, count(2))
        second, prime_calls = search(p, primes)
        if first != second:
            raise AssertionError((p, first, second))
        if p < 1000:
            squares = {x * x % p for x in range(1, p)}
            if next(x for x in range(2, p) if x not in squares) != first:
                raise AssertionError((p, first))
        writer.writerow([p, first, integer_calls, prime_calls])
        largest = max(largest, (first, -p))
        for group in ("all", "p=1 mod 120") if p % 120 == 1 else ("all",):
            groups[group][0].append(integer_calls)
            groups[group][1].append(prime_calls)
    for group, samples in groups.items():
        for method, series in zip(("integers", "primes"), samples):
            p95 = quantiles(series, n=100, method="inclusive")[94]
            print(group, method, len(series), sum(series), mean(series),
                  median(series), p95, max(series), file=sys.stderr)
    print("largest least nonresidue and first modulus:", largest[0],
          -largest[1], file=sys.stderr)


if __name__ == "__main__":
    main()
