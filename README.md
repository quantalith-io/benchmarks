# Reproducible blockchain benchmarks

**QUANTALITH Open Research — First Edition** · v1.0.0

[EVM data](data) · [Bitcoin](bitcoin/TECHNICAL.md) · [Solana](solana/TECHNICAL.md) · [Batch checks](verify.mjs)

**Historical local measurements and offline consistency checks** | Synthetic inputs only

What changes when setup, multiple recipients and failed controls are counted separately? The data below retain those distinctions. No live fees or market prices are quoted.

## Selected results

| Local workload | Gas | Boundary |
|---|---:|---|
| Cached ML-DSA-65 | 1,246,686 | Native transfer in the lifecycle trial |
| leanSPHINCS | 293,930 | Same action class in a separate profile |
| LMS H10 W4 | 366,844 | First payment in the Anvil ABI trial |
| leanSPHINCS | 284,317 | First payment in that ABI trial |
| Ordered batch of 32 | 1,390,639 | Total, compared with 8,965,316 for separate payments |

The batch mean is 43,457.46875 gas per recipient. The first individual payment in that experiment used 296,765 gas. No equivalent security level is inferred.

## Reproduce the checks

Use Node.js 22.18.0 and Python 3.11 or later with assertions enabled. No installed packages, key material, external nodes or paid APIs are required.

```sh
node verify.mjs
(cd bitcoin && python3 -B verify.py)
(cd solana && python3 -B verify.py)
```

These commands check arithmetic, negative observations and sanitized transcripts. They do not execute the original networks or remeasure gas. For in-memory verification and compiler checks see [quantum-vault](https://github.com/quantalith-io/quantum-vault).

## Beyond EVM

The Bitcoin fee example reports 4.65 and 9.30 sat/vB for two packages. The Solana transcripts distinguish 197 QA/4 receipts from 245 QA/5 receipts. Receipt counts include failed controls. No per-operation CU or production price estimate is inferred.

## Edition guide

[Methods](TECHNICAL.md) · [References](REFERENCES.md) · [Release notes](RELEASE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [License](LICENSE) · [Notices](NOTICE)

[governance](https://github.com/quantalith-io/governance) · [research](https://github.com/quantalith-io/research) · [quantum-vault](https://github.com/quantalith-io/quantum-vault) · [recovery](https://github.com/quantalith-io/recovery) · [quantum-wallet-checker](https://github.com/quantalith-io/quantum-wallet-checker)

[QUANTALITH](https://quantalith.io) · [Organization](https://github.com/quantalith-io)
