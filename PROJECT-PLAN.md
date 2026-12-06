# Catecash project plan

**Updated:** 2026-12-02 Pacific time.
**Release status:** The project operator confirmed mainnet sign-off on 2026-12-02 Pacific time. Mainnet is mining with public peers, an explorer, and wallet gateways. Supporting release evidence and follow-up checks are tracked below.

This is the cross-repository plan. Detailed gates remain in the [mainnet checklist](https://github.com/catecash/zebra/blob/main/docs/catecash/mainnet-checklist.md), [wallet plan](https://github.com/catecash/zebra/blob/main/docs/catecash/wallet-plan.md), [pool plan](https://github.com/catecash/catecash-gpu-miner/blob/main/POOL_PLAN.md), and [swap steps](https://github.com/catecash/catecash-bridge/blob/main/docs/solana-swap-implementation-steps.md). Some older plans still describe the state before mining began; reconcile their status text against dated evidence without marking unproven gates complete.

## Outcomes

1. A verifiable independent Equihash chain with frozen Catecash identity, 5,000 CATE subsidy, 25-second target, 240-block coinbase maturity, and reviewed supply accounting.
2. Recoverable, chain-checked wallets that pass funded transparent and shielded send, restore, wrong-chain, and reorg tests on each released platform.
3. Open independent mining with observable node agreement and a pool whose shares, allocations, and payouts can be independently reconciled.
4. Explorer, indexer, gateways, website, and monitoring that avoid key exposure and privileged public RPC. Hosted services run in containers; server secrets are read-only mounts outside build contexts.
5. A separately reviewed native CATE ↔ Solana USDC market. No production swap or bridge is live.
6. A Catecash digital asset store with wallet-based Web3 sign-in.

*Done* below means the bounded result has evidence. *In progress* means code or a rehearsal exists while the release gate remains open. There is no committed launch date while critical gates remain open.

## Completed work and current gaps

| Workstream | Status | Evidence of work completed | Next acceptance milestone |
| --- | --- | --- | --- |
| Chain and peering | In progress | [Zebra network support](https://github.com/catecash/zebra/commit/d2eb0577f), [public bootstrap peers](https://github.com/catecash/zebra/commit/9edd1939b), [verified seeds](https://github.com/catecash/zebra/commit/005c3c1b4), and a [settled height-8000 checkpoint](https://github.com/catecash/zebra/commit/03e621bd5) are committed. Private mining began 2026-11-24 UTC; public peers and mining followed. | Frozen consensus contract, high-supply live checks, independent review, and reproducible release artifacts. |
| Network incident and health | In progress | The local 2026-11-26/27 UTC incident report records a competing branch near height 8985, delayed convergence, checkpoint deployment to five RPC nodes and three seeds, and concentrated payouts from the operator's own GPU miner. An incorrect temporary P2P block was reversed. | Diagnose propagation delay and concentration; test reorg and outage response; keep independent tip/supply monitoring. |
| Wallet gateway | Complete | [Zaino Catecash indexing](https://github.com/catecash/zaino/commit/2ac8f4c5) and [Docker secret exclusion](https://github.com/catecash/zaino/commit/2879e888) are committed. The [hosted candidate record](https://github.com/catecash/zebra/blob/main/docs/catecash/mainnet-hosted-candidate.md) records checks for mainnet chain identity, wide-zero balance, TLS wallet access, and blocked `SubmitBlock`. | Monitor sustained sync and balance accuracy on the current chain. |
| Operations, security, and release readiness | Complete | The project team marked this [roadmap milestone](https://github.com/orgs/catecash/projects/1) complete. | Track release evidence and operational follow-up below. |
| Wallet engine and iOS | Awaiting App Store approval | The iOS app has been submitted to Apple for App Store review. [Zingolib Catecash support](https://github.com/catecash/zingolib/commit/ed64e1189) and the [maturity correction](https://github.com/catecash/zingolib/commit/a04206112) are committed. [Mobile integration](https://github.com/catecash/zingo-mobile/commit/df8841663) exists. An operator iPhone received a confirmed 4,999.99985000 CATE sweep, and a separate beta passed focused tests. | Record Apple's review outcome and continue clean-device restore, funded send, wrong-chain, and reorg tests. |
| Browser wallets | In progress | Chrome, Brave, Firefox, and Safari alpha forks exist. [Chrome Ironwood support](https://github.com/catecash/catecash-chrome-wallet/commit/6fb7f32) is committed; [external reward shielding is held](https://github.com/catecash/catecash-chrome-wallet/commit/3a77707) until backup is ready. [Website downloads](https://github.com/catecash/website) identify alpha packages. | Clean-profile recovery of both accounts, funded mainnet sends and shielding, reorg behavior, platform packaging, review. |
| Desktop wallet | In progress | [Zingo PC Catecash branding](https://github.com/catecash/zingo-pc/commit/52f5e7e9) is committed. | Pin and rebuild the Catecash engine; pass funded wallet and release tests on selected desktop targets. |
| Explorer and web | In progress | CateScan has [supply/cadence](https://github.com/catecash/catescan/commit/f339173), a [hash-rate chart](https://github.com/catecash/catescan/commit/2dbb621), and [shielded pool display](https://github.com/catecash/catescan/commit/a3cf078). The website has network and wallet pages and a [pool development page](https://github.com/catecash/website/commit/4020c4e). | Compare explorer figures with independent nodes; align public claims with candidate/release status; promote website changes through dev → test → main checks. |
| Solo miners and pool | First payout check complete | The [Catecash GPU Miner](https://github.com/catecash/catecash-gpu-miner) submitted accepted shares to the public mainnet pool on 2026-12-01 Pacific time. The project operator confirmed completion of the first end-to-end payout check on 2026-12-02 Pacific time. The endpoint reported both enabled and paused states during checks. See the [pool guide](https://catecash.com/pool/) for rules and the [live status](https://pool.catecash.com/v1/status) before starting. | Extend payout reconciliation to both reward plans. Complete signer isolation, multi-worker and recovery rehearsals, and independent ledger review. |
| Monitoring and chain audit | Snapshot audit passed | On 2026-12-01 Pacific time, two mainnet nodes agreed at their highest shared scanned height, 26,935, and the structural audit flagged no chain or reported supply anomalies. A fresh, offline Zebra verifier with later checkpoints disabled replayed through height 26,951, including 124 non-coinbase transactions, and matched both nodes at the snapshot. | Publish dated audit evidence, rehearse outage and divergence alerts, and complete an independent implementation or consensus review. |
| Solana swap | In progress | [Design and local HTLC proof](https://github.com/catecash/catecash-bridge/commit/3680bee) are committed. Local devnet CATE claim/refund and Solana local-validator mock-USDC escrow were rehearsed. | Adversarial program tests, wallet Trade and recovery flows, measured timeout margin, independent review, limited public test. |
| Catecash token design and implementation | DevNet testing | The token implementation is deployed to DevNet, where testing is underway. | Record DevNet test results and resolve any findings before advancing toward mainnet. |
| Digital asset store | Planned | The launch plan includes a digital asset catalog and Web3 sign-in with a wallet-signed challenge. | Define the first catalog and checkout flow. Verify wallet sign-in, session handling, checkout, and asset delivery in a test environment before launch. |

## Critical path and evidence gates

### 1. Stabilize the running candidate

- [x] Record the operator’s mainnet sign-off on 2026-12-02 Pacific time.

- [ ] Publish a sanitized dated report with exact node versions, genesis/checkpoint hashes, peer observations, tip agreement, supply and incident follow-up. Keep host credentials and private operational details out of Git.
- [ ] Investigate the height-8985 propagation delay and 91–94% recent block payout concentration. Payout-address share is not a direct hash-power measurement. Document an evidence-based response threshold.
- [ ] Preserve auditor history and rehearse alerts for fork, stale node, lost peer and recovery. Test image rollback on a nonproduction network.

### 2. Freeze and verify the protocol

- [ ] Publish one reviewed manifest and independent vectors for genesis, magic/ports, address and viewing-key formats, branch ID, Equihash, DigiShield, fees, shielded activation, replay separation and upgrade policy. Reconcile the older [protocol plan](https://github.com/catecash/zebra/blob/main/docs/catecash/protocol-plan.md) with the implementation.
- [ ] Capture blocks 4,200 and 4,201 on a controlled chain; compare exact issuance, pool and address totals across independent Zebra nodes, Zaino and Zingolib. If payout rotation spreads rewards, use a separate fixed-address rehearsal for the old single-address limit.
- [ ] Test values above JavaScript's exact-integer range and signed/unsigned 64-bit boundaries, plus live maturity, shielded transfers, restart, reindex and deliberate reorg. Publish expected and observed values.
- [ ] Run an independently operated public testnet with final rules and an issue/fix ledger. Complete independent consensus, supply, wallet key and cross-chain replay review; resolve critical findings.

### 3. Release recoverable wallets

- [ ] Automate node → Zaino → Zingolib → app checks for fresh wallet, backup/restore, transparent and supported shielded sends, wrong chain, maturity, reorg, failover and sustained sync.
- [x] Submit the iOS app for App Store review.
- [ ] Record Apple's review outcome and release evidence.
- [ ] Select Android and desktop targets and publish pinned Catecash bindings with hashes.
- [ ] Complete browser backup migration and clean-profile restore before lifting the external shielding hold or treating alpha packages as production releases.

### 4. Open participation and services

- [ ] Enforce the [build input integrity requirement](docs/ARCHITECTURE.md#nonfunctional-requirement-build-input-integrity) across release builds: verify locked Cargo and JavaScript packages, iOS dependencies and downloaded build artifacts, and pinned SHA-256 downloads before use; fail on missing or mismatched integrity. Retain input provenance plus an artifact digest that deployment checks before promotion. Record a successful build and a deliberate mismatch failure for each applicable build path.
- [ ] Publish node and miner releases with hashes, source provenance, peer diversity and independent sync instructions.
- [x] Verify that the mainnet pool issues work and accepts shares from the Catecash GPU Miner.
- [x] Reconcile one mainnet pool payout from accepted shares through miner credits to its on-chain transaction. The project operator confirmed completion on 2026-12-02 Pacific time.
- [ ] Reconcile accepted shares and credits under both pool plans against on-chain payouts. Verify signer isolation, payout receipts, outage and reorg recovery, and complete an independent ledger audit.
- [ ] Check explorer, gateway, website and monitoring externally. Use the website [deployment guide](https://github.com/catecash/website/blob/main/docs/deployment.md) for each dev → test → main promotion.
- [x] Verify the public faucets end to end. On 2026-12-02 Pacific time, one public website claim of 0.1 CATE completed and confirmed on the matching chain for [devnet](https://catecash.com/faucet/devnet/), [testnet](https://catecash.com/faucet/testnet/) and [mainnet](https://faucet.catecash.com/). All three public faucet configurations reported claims enabled. See the [launch announcement](https://github.com/catecash/.github/discussions/6) and [website release commit](https://github.com/catecash/website/commit/7d70cd86dae6794a38c5317b262b58bbb8224fee).

### 5. Prepare the digital asset store

- [ ] Define the launch catalog, checkout, and how a purchased asset is delivered or made available to the buyer.
- [ ] Test Web3 sign-in with a domain-bound, single-use wallet challenge, expiry, and logout. Verify the checkout and delivery flow in a test environment before launch.

### 6. Develop the optional market

- [ ] Finish Solana exact-mint escrow and claim/refund tests; freeze program ID, upgrade authority, token mint, fees and deadlines.
- [ ] Add browser Trade and durable CATE HTLC recovery, with client verification of both chains. Rehearse stopped services, delayed confirmations, reorgs and both claim/refund outcomes.
- [ ] Complete independent program, wallet and recovery reviews and a limited public test before real funds. The older EVM bridge prototype is not this market's settlement path.

## Open decisions

| Decision | Current default | Closing evidence |
| --- | --- | --- |
| Mainnet sign-off | Done | Operator confirmation on 2026-12-02 Pacific time. Track the launch checklist, independent review, and signed artifacts in the release gates above. |
| Final network/address parameters | Candidate values | Versioned contract and cross-component positive/negative vectors. |
| Public pool fee, payout floor and cadence | [Rules published](https://catecash.com/pool/#rewards). The project operator confirmed the first payout check. Availability follows the [live pool status](https://pool.catecash.com/v1/status). | Extend reconciliation to both reward plans and approve the signer design. |
| Browser mainnet spending/external shielding | Alpha restrictions | Funded recovery/send tests and security review. |
| Production Solana program and deadlines | No public swaps | Audit, measured timing margin and outage/recovery report. |

For each milestone, link its commit or release, dated test report, observed result and unresolved findings. Update this plan after incidents and before public release claims. Publish sanitized evidence and hashes; keep private records out of the repository.
