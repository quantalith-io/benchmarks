# Recovery as an atomic change of authorities

## Scope and layout

Agave transcripts come from separate local programs. The QA/5 observation used Agave 4.4.2. Data files retain the program digest, ordered step index, result code, aggregate outcome and public control labels. We removed transaction signatures, transaction hashes, slots, genesis and all account identifiers. The four index gaps per run correspond to SPL preparation. The verifier checks the projection. It cannot authenticate the original ledger.

The [C fragments](https://github.com/quantalith-io/quantum-vault/tree/main/solana/fragments) illustrate the account parser, opening logic, settlement and Classic Token checks. They depend on a surrounding program, verifier arena and the SBF ABI. Never compile them as a standalone authorization program. The Python packet helper covers phase 101, not the entire coordinator.

## Protocol boundary

A QA/5 vault occupies 4,104 bytes. The nonce starts at 2016, the guardian generation at 2032 and the current emergency Ed25519 and ML-DSA-65 keys at 2048 and 2080. Scratch space is 22,528 bytes. Proofs bind the QA/5 tag, operation, role, domain, program, vault, scratch account, authorities, amount, nonce, sequence and operation-specific data.

1. Reconcile open stages before advancing. Reserve the next sequence. Keep the existing guardian installed.
2. Upload successor Ed25519 and ML-DSA keys with ordered offsets in phase 105. Upload verification material with phase 101. Reject gaps and overrun.
3. For recovery verify the current guardian, the fresh active pair and the successor guardian, in order. Each role binds the same transition under a distinct role byte. A missing final signer prevents settlement.
4. Only the last successful verification installs both new pairs and increments generation and nonce. A cancellation discards the stage without rewinding the sequence. A lost response requires reconciliation before further action.

## Migration and evidence

QA/4 left 2,222 test lamports at the source once the old active signer was discarded. QA/5 pins the immediate migration destination. Its current hybrid active authority controls late forwarding with the source sequence and destination nonce bound. For SPL the canonical token account belongs to the fixed destination PDA. Substituting another token account was rejected.

QA/5 recorded 241 labeled steps, of which 12 were expected rejections, and four token setup transactions. Three cold recoveries included two on the same destination. The recipient gained 6,000 plus 3,333 test lamports and 900 raw token units. No late lamports remained in this scenario. Code 65 denotes the incorrect proof control, 67 includes authority and route rejections, and 68 denotes the altered token destination in this test.

Coverage stops at one migration hop, Classic Token, controlled fees and synthetic inputs. Intermediate-key loss on a longer route, arbitrary token extensions, device key isolation, independent audit and public finality remain unverified. Never infer an unrestricted fallback withdrawal.
