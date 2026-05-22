"""
Goldbach Conjecture — Large Scale Verification (10^6 → 10^9)
================================================
Strategy:
1. Generate prime table up to 10^6 using Sieve of Eratosthenes (for fast small prime lookup)
2. Miller-Rabin primality test (for large prime checking)
3. Block verification, report progress every 10^5 even numbers
4. Record and output violating even numbers (if any)
"""

import numpy as np
import time

# ====================== Primality Test (Miller-Rabin) ======================
def is_prime_mr(n, k=10):
    """Miller-Rabin primality test. n > 3, odd."""
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0: return False
    
    # write n-1 = d * 2^s
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    
    # witnesses
    for _ in range(k):
        a = np.random.randint(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

# ====================== Sieve of Eratosthenes (Small Prime Table) ======================
def sieve(limit):
    is_prime = np.ones(limit + 1, dtype=bool)
    is_prime[0:2] = False
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            is_prime[p*p:limit+1:p] = False
    return is_prime

# ====================== Main Verification Function ======================
def verify_goldbach(N_max, small_prime_limit=10**6, block_size=10**5):
    """
    Verify all even numbers 4 ≤ n ≤ N_max.
    small_prime_limit: size of small prime table (for fast lookup).
    block_size: report progress every block_size verified evens.
    """
    print(f"Generating small prime table up to {small_prime_limit}...")
    t0 = time.time()
    small_is_prime = sieve(small_prime_limit)
    small_primes = [p for p in range(2, small_prime_limit + 1) if small_is_prime[p]]
    print(f"Small prime table generation complete: {len(small_primes)} primes, time {time.time()-t0:.2f}s")
    
    violations = []
    verified = 0
    total_even = (N_max - 2) // 2  # number of evens 4,6,...,N_max
    t_start = time.time()
    
    for n in range(4, N_max + 1, 2):
        found = False
        
        # Strategy: first use small prime table for quick lookup
        for p in small_primes:
            if p > n // 2:
                break
            complement = n - p
            # If complement falls inside the small prime table, just look up
            if complement <= small_prime_limit:
                if small_is_prime[complement]:
                    found = True
                    break
            else:
                # complement exceeds small prime table, use Miller-Rabin test
                if is_prime_mr(complement):
                    found = True
                    break
        
        if found:
            verified += 1
        else:
            violations.append(n)
        
        # Progress report
        if verified % block_size == 0:
            elapsed = time.time() - t_start
            progress = verified / total_even
            eta = elapsed / progress * (1 - progress) if progress > 0 else 0
            print(f"  Verified {verified}/{total_even} ({progress*100:.1f}%), "
                  f"violations {len(violations)}, elapsed {elapsed:.1f}s, ETA {eta:.0f}s")
    
    total_time = time.time() - t_start
    return verified, violations, total_time

# ====================== Run ======================
if __name__ == "__main__":
    np.random.seed(42)  # fix random seed for Miller-Rabin reproducibility
    
    # Start from 10^6 as warm-up, then extend up to 10^9
    for N in [10**6, 10**7, 10**8, 10**9]:
        print(f"\n{'='*60}")
        print(f"Verification range: 4 ≤ n ≤ {N}")
        print(f"{'='*60}")
        
        verified, violations, elapsed = verify_goldbach(N, small_prime_limit=10**6)
        
        print(f"\nResult: Verified {verified} even numbers, violations {len(violations)}, "
              f"total time {elapsed:.1f}s")
        if violations:
            print(f"Violating even numbers (first 10): {violations[:10]}")
        else:
            print("✅ All even numbers satisfy the Goldbach conjecture.")