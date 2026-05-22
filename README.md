# Goldbach Conjecture – Numerical Verification & Information Dynamics Framework

This repository provides two independent Python implementations for verifying the **Goldbach conjecture** (every even integer > 2 can be expressed as the sum of two primes) up to very large bounds. The code supports the numerical experiments described in the paper:

> **Kai Huang, *A Proof of the Goldbach Conjecture within the Information Dynamics Framework* (2026).**  
> [https://doi.org/10.5281/zenodo.20339404](https://doi.org/10.5281/zenodo.20339404) 

The paper presents a theoretical proof using the Information Dynamics framework and includes numerical verification for all even integers up to **10⁸** (49,999,999 numbers) with **zero violations**.

## 📁 Repository Contents

| File | Description |
|------|-------------|
| `goldbach_sieve_1e6.py` | Deterministic verification up to 1,000,000 using a full sieve of Eratosthenes. |
| `goldbach_large_scale.py` | Scalable verification using a small prime table (≤10⁶) + Miller‑Rabin primality test. Can reach 10⁹ or higher. |

## 🚀 Verification Methods

### 1. Deterministic Sieve (`goldbach_sieve_1e6.py`)
- Generates all primes up to `N_max` via a boolean sieve.
- For each even `n`, checks if `n-p` is prime for `p ≤ n/2`.
- **Absolute certainty** (no probabilistic steps), but memory‑intensive for `N_max > 10⁷`.

### 2. Large‑Scale Verification (`goldbach_large_scale.py`)
- Builds a small prime table up to `10⁶` using the sieve.
- For a given even `n`:
  - First tries small primes `p` where `n-p` is within the table.
  - For larger complements, uses the **Miller‑Rabin** primality test (deterministic for numbers < 2⁶⁴ with fixed bases, otherwise probabilistic).
- Memory efficient and suitable for `n` up to **10⁹** or more.

Both implementations follow the search strategy inspired by the paper’s coupling matrix \( K_G(n) = \sqrt{2\log n} \): they start from `n/2` and move outward, quickly finding a balanced decomposition.

## 📊 Numerical Results (from the paper)

The paper reports a complete verification for all even integers from 4 to \(10^8\):

| Range (even n) | Number of evens | Violations |
|----------------|----------------|------------|
| [4, 10⁵]       | 49,999         | 0          |
| [4, 10⁶]       | 499,999        | 0          |
| [4, 10⁷]       | 4,999,999      | 0          |
| [4, 10⁸]       | 49,999,999     | 0          |

✅ **No counterexample found.**  
The average number of trial primes per even integer is ~15, much lower than an unguided random search.

## 🛠️ Usage

### Requirements
- Python 3.7+
- `numpy` (for boolean array operations)

Install NumPy if needed:
```bash
pip install numpy
```

### Run deterministic sieve (up to 1 million)
```bash
python goldbach_sieve_1e6.py
```
Expected output:
```
Goldbach Conjecture — Extended Verification
============================================================
Range: 4 ≤ n ≤ 1000000
Verified: 499999 even numbers
Violations: 0
✅ All even numbers in this range satisfy Goldbach's conjecture.
   This supports the Information Dynamics prediction.
```

### Run large‑scale verifier (default: up to 10⁶, modify for higher)
```bash
python goldbach_large_scale.py
```
The script is pre‑configured to run for `10⁶`, `10⁷`, `10⁸`, `10⁹`.  
**Warning:** Running up to `10⁹` may take several hours/days depending on hardware.

Example output snippet for `10⁶`:
```
Generating small prime table up to 1000000...
Small prime table generation complete: 78498 primes, time 0.23s
  Verified 100000/499999 (20.0%), violations 0, elapsed 3.2s, ETA 13s
...
Result: Verified 499999 even numbers, violations 0, total time 15.6s
✅ All even numbers satisfy the Goldbach conjecture.
```

## ⚠️ Notes

- The Miller‑Rabin test in `goldbach_large_scale.py` uses random bases. For rigorous verification of huge ranges, you may replace it with a deterministic set of bases (e.g., [2, 3, 5, 7, 11] for numbers < 2¹⁶⁰). The paper’s numerical experiments up to 10⁸ used a deterministic Miller‑Rabin implementation.
- The paper’s theoretical proof is **independent** of the numerical code – the code serves as empirical support.
- For reproduction of the exact paper results (up to 10⁸), we recommend using the large‑scale verifier with `N_max = 10**8` and a deterministic Miller‑Rabin.

## 📖 Citation

If you use this code in your work, please cite:

```bibtex
@article{huang2026goldbach,
  title   = {A Proof of the Goldbach Conjecture within the Information Dynamics Framework},
  author  = {Kai Huang},
  year    = {2026},
  doi     = {10.5281/zenodo.20339404}
}
```
