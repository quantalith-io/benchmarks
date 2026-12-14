# Methods and boundaries

## Signature and transaction sizes

| Post-quantum component | Signature bytes | Scope |
|---|---:|---|
| ML-DSA-65 | 3,309 | FIPS 204 signature only |
| LMS H10 W4 | 2,508 | Fixed ABI trial |
| leanSPHINCS | 5,646 | Experimental ABI trial |

The signature lengths exclude the classical signature and transaction envelope. Payment calldata, public keys, verifier deployment and chain-specific publication charges are distinct quantities. The Anvil ABI trial used Solidity 0.8.39 and Osaka rules on local chain 31337. The lifecycle and batch records used EthereumJS Osaka and synthetic time. No standalone verifier gas is inferred by subtracting unrelated transactions.

## Four independent datasets

| File | Scope | Interpretation |
|---|---|---|
| first-repeat.json | Anvil, chain 31337, Osaka, ABI calls | First and second native transfers to the same destination. LMS H10 W4 and leanSPHINCS are different security profiles. The H5 W1 smoke test does not recreate these measurements. |
| lifecycle.json | EthereumJS Osaka, synthetic time | Thirteen successful operations per profile. lean is ECDSA AND leanSPHINCS n18. ml65Cached is ECDSA AND ML-DSA-65 with four authority caches. Compare costs only within the recorded workloads. |
| batches.json | Separate EthereumJS Osaka scenario | Each branch starts from the same state. Compare an ordered batch against the first N individual payments. The 32-recipient transaction used 1,390,639 gas, or 43,457.46875 per recipient. The first individual payment used 296,765 gas. |
| factory.json | Legacy and event factory controls | Three creations added 1,964 gas each. The legacy destination control and three transfers had zero delta. |

For a quoted gas price p in wei, execution cost is gasUsed times p. For N users sharing infrastructure, a planning allocation is shared deployment divided by N, plus activation and actual authority setup for each account. Add network-specific publication and operator fees only when outside the quoted execution total. Calldata bytes are reported separately. No price, L2 fee or adoption assumption is embedded here.

The lifecycle totals are 3,969,077 and 16,371,206 gas excluding setup, failed controls, funding and activation. Cached ML-DSA preparation added 33,054,240 in that scenario. Do not combine costs from other rows or infer equivalent cryptographic assurance.

## Negative evidence

The batch records contain order, amount, count, missing-signature, invalid-proof and replay rejections. An oversized batch and a failing last payment are extra controls in the largest branch. These are historical outcomes.

See data/rollback.json. An authenticated reference rejected a stale signer copy when the reference remained current. Restoring both to generation nine reopened the older state. No signature was requested after that observation. A ledger nonce cannot count every private signing request. The experiment does not establish a durable cross-device bound for leanSPHINCS. LMS additionally requires strict one-time leaf discipline. ML-DSA-65 remains the baseline.


[Bitcoin methodology](bitcoin/TECHNICAL.md) · [Solana methodology](solana/TECHNICAL.md) · [EVM verification](https://github.com/quantalith-io/quantum-vault/blob/main/TECHNICAL.md)
