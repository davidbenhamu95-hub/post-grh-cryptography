"""Benchmark two exact searches for the least quadratic nonresidue.

Requires Python 3.12 and SymPy. Run: python grh_jacobi_benchmark.py
Writes timings and paired batch measurements to grh_jacobi_timings.csv.
"""
import csv
import itertools
import platform
import random
import statistics
import time

import sympy
from sympy.external.gmpy import GROUND_TYPES, jacobi

SEED = 20261127
SAMPLE_SIZE = 120
BATCH_SIZE = 20
ROUNDS = 15


def sieve(limit):
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for candidate in range(2, int(limit**0.5) + 1):
        if flags[candidate]:
            start = candidate * candidate
            flags[start::candidate] = b"\x00" * ((limit - start) // candidate + 1)
    return [value for value, prime in enumerate(flags) if prime]


def least_nonresidue(modulus, candidates):
    for candidate in candidates:
        if jacobi(candidate, modulus) == -1:
            return candidate
    # Preserve completeness even if the precomputed list is exhausted.
    return least_nonresidue(modulus, itertools.count(2))


def integer_search(modulus):
    return least_nonresidue(modulus, itertools.count(2))


def generate(bits, residue, step, rng):
    selected = set()
    while len(selected) < SAMPLE_SIZE:
        candidate = rng.getrandbits(bits) | (1 << (bits - 1))
        candidate += (residue - candidate) % step
        if candidate.bit_length() == bits and sympy.isprime(candidate):
            selected.add(candidate)
    return sorted(selected)


def elapsed(function):
    start = time.perf_counter_ns()
    result = function()
    return time.perf_counter_ns() - start, result


def main():
    print(f"Python {platform.python_version()}, SymPy {sympy.__version__}, "
          f"Jacobi backend {GROUND_TYPES}, {platform.system()} {platform.machine()}",
          flush=True)
    rng = random.Random(SEED)
    with open("grh_jacobi_timings.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["bits", "group", "round", "batch", "size", "sieve_ns",
                         "integers_ns", "primes_ns"])
        for bits in (64, 256, 1024):
            # Since ln(2) < 0.694, this covers 2 ln(p)^2 for every bits-bit p.
            limit = 2 * (694 * bits)**2 // 1_000_000 + 1
            setup_runs = [elapsed(lambda: sieve(limit)) for _ in range(ROUNDS)]
            candidates = setup_runs[-1][1]
            setup = statistics.median(value for value, _ in setup_runs)

            def prime_search(modulus):
                return least_nonresidue(modulus, candidates)

            for group, step in (("odd", 2), ("1_mod_120", 120)):
                moduli = generate(bits, 1, step, rng)
                for modulus in moduli:
                    expected = next(a for a in itertools.count(2)
                                    if pow(a, (modulus - 1) // 2, modulus) == modulus - 1)
                    assert integer_search(modulus) == prime_search(modulus) == expected
                rows = []
                for round_index in range(ROUNDS):
                    rng.shuffle(moduli)
                    for batch in range(0, SAMPLE_SIZE, BATCH_SIZE):
                        inputs = moduli[batch:batch + BATCH_SIZE]
                        methods = (integer_search, prime_search)
                        if (round_index + batch // BATCH_SIZE) % 2:
                            methods = methods[::-1]
                        timings = {}
                        for method in methods:
                            duration, _ = elapsed(lambda: [method(p) for p in inputs])
                            timings[method] = duration
                        baseline = timings[integer_search]
                        optimized = timings[prime_search]
                        setup_time = setup_runs[round_index][0]
                        writer.writerow([bits, group, round_index, batch // BATCH_SIZE,
                                         len(inputs), setup_time, baseline, optimized])
                        rows.append((baseline, optimized))
                median_integer = statistics.median(a for a, _ in rows) / BATCH_SIZE
                median_prime = statistics.median(b for _, b in rows) / BATCH_SIZE
                paired = statistics.median(a - b for a, b in rows) / BATCH_SIZE
                break_even = int(setup // paired) + 1 if paired > 0 else None
                print(bits, group, limit, int(setup), median_integer, median_prime,
                      paired, break_even, flush=True)


if __name__ == "__main__":
    main()
