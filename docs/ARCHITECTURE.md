# Catecash node, token data, DEX, and wallet

**Status:** conceptual architecture. The standing-sale transaction flow is a local prototype, not a deployed trading service.

## Logical architecture

Arrows point from a consumer to a dependency. The Catecash node has no runtime dependency on the other components.

```mermaid
flowchart LR
  N[Catecash node<br/>native chain validity and RPC]
  R[Token indexer and relay API<br/>derived token state]
  D[DEX<br/>standing offers and transaction coordination]
  W[Wallet<br/>review and signatures]
  R -->|reads canonical chain| N
  D -->|reads advisory token state| R
  D -->|chain access and final broadcast| N
  W -->|chain state and ordinary CATE sends| N
  W -->|token balance, history, and tip| R
  W -->|offer and partial-signature flow| D
```

The node validates the native chain independently. The token indexer reads that chain and omits invalid OP_RETURN token operations from derived balances and counts; their raw transactions remain. The DEX reads the relay's advisory token view and node chain data, coordinates a standing offer and both parties' signatures, then submits only a complete native transaction. The wallet reviews the relay source, indexed tip, and trade terms before its owner signs.

## Proposed physical service layout

This diagram shows separate service boundaries and network access, **not** a decision about physical hosts. It is a proposed layout; standing-sale support is not deployed.

```mermaid
flowchart LR
  subgraph NS[Node service]
    N[Catecash node]
    C[(Chain database)]
    N --> C
  end
  subgraph TS[Token service]
    I[Private token indexer]
    R[Public read-only relay API]
    R -->|reads derived state| I
  end
  subgraph DS[DEX service]
    D[Offer listing and transaction coordinator]
  end
  subgraph UD[User device]
    W[Wallet]
  end
  I -->|private chain access| N
  D -->|advisory token view| R
  D -->|chain access and final broadcast| N
  W -->|offers and partial signatures| D
  W -->|token view and indexed tip| R
  W -->|native chain access| N
```

The private indexer depends only on node chain data. The public relay API serves that indexer's results; it does not validate blocks or independently decide token balances. The DEX and wallet may use a chosen relay instance, and anyone can run one. The node continues to operate if the token or DEX services are unavailable. Service boundaries do not require separate machines; host placement remains undecided.

## Responsibilities

**Node.** Catecash nodes independently validate blocks, ordinary CATE transactions, signatures, and UTXO spending, and serve chain data through RPC. They neither call nor require the token indexer, relay API, DEX, or wallet. They do not maintain a CATE-20 balance ledger or use a relay's balance report to decide whether a block is valid.

**CATE-20 message compatibility.** Every binary `CAT2` inscription already carries a mandatory format version in payload byte 4, after the four-byte marker. Future CATE-20 revisions must preserve valid historical meanings and keep version 1 operations usable under their original rules, including eligible Devnet mints and transfers after the version 1 deployment cutoff. They do not reopen version 1 deployment or make those operations active on Testnet or Mainnet. Readers select the exact layout by the encoded version and leave unsupported versions inert; new fields require explicit activation and compatibility vectors. The [CATE-20 specification](https://github.com/catecash/catecash-token/blob/main/SPEC.md#forward-compatibility-rule) defines the full requirement. A separately activated node-valid token namespace begins with its own empty state; historical overlay balances do not automatically become node-valid balances.

**Token indexer and relay.** The indexer reads canonical node chain data and interprets OP_RETURN token records in chain order. Malformed or invalid token operations do not change its derived token balances or counts; their raw transactions remain on-chain. A public read-only relay API exposes the indexer's status, balances, and history. Anyone may run an independent instance. Clients should show which instance supplied the information and its indexed height/hash so users can judge freshness.

**DEX.** The DEX uses a chosen relay's token information as an advisory view and a node for chain access. For a proposed standing sale, it lists offers, assembles one transaction containing native CATE payment and the token OP_RETURN record, coordinates the seller's partial signature and the buyer's funding and signature, checks the required terms and signatures, and submits only a complete native transaction. It does not hold either party's keys or funds.

**Wallet.** Full token trading uses node chain data, a selected relay's token view, and DEX offers. The wallet shows the trade terms, relay source, and indexed tip before its owner chooses whether to sign. Ordinary CATE sends and receives can continue through the node when the relay or DEX is unavailable.

## Nonfunctional requirement: build input integrity

Every downloaded package or other build input must pass cryptographic integrity verification **before** it is used in a build. Use locked dependency resolution and the package manager's integrity checks: verify Rust registry crates against the checksums in `Cargo.lock`, and JavaScript packages against the integrity entries in the committed lockfile. This also applies to iOS inputs, including CocoaPods and Swift Package Manager dependencies, binary frameworks, and downloaded build artifacts: verify their downloaded bytes against package-manager integrity metadata or a pinned cryptographic digest. A version or URL alone is insufficient. For direct artifact downloads, pin an expected SHA-256 digest in reviewed build configuration and compare it with the downloaded bytes. Missing integrity metadata, an unexpected lockfile change during the build, or a checksum mismatch must stop the build; do not fall back to an unverified mirror or package.

Record the verified input/lockfile provenance and the resulting artifact digest with each release candidate. Before deployment, check that provenance record and verify that the artifact to deploy has the recorded digest; deploy only that verified artifact. This requirement covers inputs consumed to create or deploy executable artifacts, not ordinary chain, relay, DEX, or other application data fetched at runtime.

## Trust and failure boundary

A properly completed, jointly signed native transaction includes the CATE payment and exact OP_RETURN bytes together. The node accepts or rejects that native transaction as a whole. It does **not** guarantee that a relay will regard the token transfer as valid. A stale or incorrect token view can make a native payment confirm while the proposed token action has no effect. Wallets should show unavailable or stale token data as such, and users may consult an independent relay before signing. Relay or DEX failure does not stop node validation or ordinary CATE use.

## Names

The project often says **relay** for the token-data service as a whole. In the existing deployment design, a private **indexer** interprets token records and a public, read-only **relay API** forwards its results. The API gateway does not validate chain blocks or independently decide token balances.
