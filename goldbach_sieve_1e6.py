"""
Goldbach Conjecture — Extended Verification up to 10^6
===========================================================
Uses a boolean sieve for O(n log log n) primality testing
and verifies Goldbach's conjecture for all even numbers up to 1,000,000.
"""

import numpy as np

def sieve_of_eratosthenes(n_max):
    """Return a boolean array where is_prime[i] = True if i is prime."""
    is_prime = np.ones(n_max + 1, dtype=bool)
    is_prime[0:2] = False
    for p in range(2, int(n_max**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p:n_max+1:p] = False
    return is_prime

def goldbach_verify_fast(n_max=10**6):
    """Verify Goldbach's conjecture using a fast sieve."""
    is_prime = sieve_of_eratosthenes(n_max)
    primes = [p for p in range(2, n_max + 1) if is_prime[p]]
    prime_set = set(primes)
    
    verified = 0
    violations = []
    
    for n in range(4, n_max + 1, 2):
        found = False
        for p in primes:
            if p > n // 2:
                break
            if is_prime[n - p]:
                found = True
                break
        if found:
            verified += 1
        else:
            violations.append(n)
    
    return verified, violations

# ====================== Main Execution ======================
print("Goldbach Conjecture — Extended Verification")
print("=" * 60)

n_max = 10**6

verified, violations = goldbach_verify_fast(n_max)

print(f"Range: 4 ≤ n ≤ {n_max}")
print(f"Verified: {verified} even numbers")
print(f"Violations: {len(violations)}")

if violations:
    print(f"First 10 violations: {violations[:10]}")
else:
    print("✅ All even numbers in this range satisfy Goldbach's conjecture.")
    print("   This supports the Information Dynamics prediction.")