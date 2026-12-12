"""Verify contact-permutation moment inscriptions for erasures and wrong readings.

For d = e + 2t, two candidates fitting the same survivor array can differ at
at most d sites. Their zeroth moments agree because both use every target.
If the stored moments of degrees 1,...,d-1 also agree, the first r moment
differences vanish for their r differing sites. The r-by-r Vandermonde matrix
on these sites is invertible modulo the prime q >= j. All r value differences
must vanish there, and the named targets 0,...,j-1 are distinct modulo q.
For d >= j the same argument only needs degrees through j-1.
"""

from itertools import combinations, permutations, product


def moments(partners, prime, damage):
    return tuple(
        sum(pow(site, degree, prime) * target for site, target in enumerate(partners)) % prime
        for degree in range(1, min(damage, len(partners)))
    )


def check_punctures(width, prime):
    """For every possible difference support, test injectivity on its complement plus moments."""
    sites = range(width)
    inputs = list(permutations(sites))
    checks = 0
    for damage in range(width + 1):
        inscriptions = [moments(partners, prime, damage) for partners in inputs]
        for kept in combinations(sites, width - damage):
            keys = {
                (syndrome, tuple(partners[i] for i in kept))
                for partners, syndrome in zip(inputs, inscriptions, strict=True)
            }
            assert len(keys) == len(inputs), (width, prime, damage, kept)
            checks += len(inputs)
    return checks


def check_noisy_arrays(width, prime):
    """Construct every received array with its exact erased support and up to t wrong targets."""
    sites = range(width)
    inputs = list(permutations(sites))
    cases = 0
    for erasures in range(width + 1):
        for errors in range(width - erasures + 1):
            damage = erasures + 2 * errors
            inscriptions = [moments(partners, prime, damage) for partners in inputs]
            for kept in combinations(sites, width - erasures):
                decoder = {}
                for partners, syndrome in zip(inputs, inscriptions, strict=True):
                    original = tuple(partners[i] for i in kept)
                    for count in range(errors + 1):
                        for wrong in combinations(range(len(kept)), count):
                            replacements = [tuple(x for x in sites if x != original[i]) for i in wrong]
                            for values in product(*replacements):
                                observed = list(original)
                                for i, value in zip(wrong, values, strict=True):
                                    observed[i] = value
                                key = (syndrome, tuple(observed))
                                assert decoder.setdefault(key, partners) == partners, (
                                    width, prime, erasures, errors, kept, key
                                )
                                cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    widths_and_primes = ((1, 2), (2, 2), (3, 3), (4, 5), (5, 5), (6, 7), (7, 7), (5, 11))
    punctures = sum(check_punctures(width, prime) for width, prime in widths_and_primes)
    arrays = sum(check_noisy_arrays(width, prime) for width, prime in widths_and_primes if width <= 4)
    print(f"{punctures} permutation/puncture checks, {arrays} noisy survivor arrays uniquely decoded")
