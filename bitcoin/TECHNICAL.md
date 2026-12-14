# The same chain view can conceal two signing histories

## Scope

Historical observations used Bitcoin Core 32.1 regtest and synthetic satoshis. PQSB denotes the pinned Espresso research construction using tagged P2WSH locks. Level 64 and level 72 are upstream parameter labels. We do not infer a NIST category or a quantum work factor from either number.

## Data dictionary

- btc-regtest.json records one restored CPU trial after its creator exited. The lock used a 2,686-byte script and the spend used 1,180 virtual bytes. An incorrect amount was rejected. Confirmation demonstrates acceptance by this node and parameter set.
- btc-change.json records a different two-lock experiment. Each authorized spend had its own reservation. Candidate counts measure search inside one attempt. The later spend consumed the first transaction's protected change. Final payments were conventional.
- btc-cpfp.json records a third experiment. The receiver raised the aggregate fee by replacing the conventional child of a fixed parent. Divide combined satoshis by combined virtual bytes. Replacing the parent under the same one-time authority was never justified.
- retained.json covers a separate level 72 run. Three pre-encrypted locks and a shared witness enabled two steps. Starting from 1,000,000 satoshis, subtract 400,000 plus 2,000, then 200,000 plus 2,000. The final experimental change was 396,000 satoshis. The funding fee lies outside this accounting boundary.

## Recovery counterexample

Assume a recovery procedure sees only an authenticated snapshot, an unspent output, a confirmed tip and an empty mempool. History A has no private use since the backup. In history B a proof was released privately after the backup, without broadcast. These inputs are identical. A procedure using only them cannot establish that the signing material remains unused. A node observing more confirmations still cannot see an unpublished proof.

The local observation check granted the restorer even a known address and a matching encrypted package at 101 confirmations. Existing locks were generated independently of the words. A P2WSH commitment cannot reconstruct that missing secret. Deterministic address discovery alone would still leave the second problem of private use unresolved.

## Decision

Refuse authorization when the witness is missing, stale or jointly restorable. Do not reset a reservation, reuse a leaf or infer freshness from the mempool. A future proposal would need an independently durable freshness mechanism or a different construction and an independent cryptographic review. No such mechanism is demonstrated here.

The Python exercise replays integer accounting and constructs the two equal observations. It contains no lock generator or signing path. Consensus safety, public relay, hardware recovery and long-run availability remain open. Conventional BIP84 ownership is a separate property.
