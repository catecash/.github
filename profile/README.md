<div align="center">
  <a href="https://catecash.com/">
    <img src="https://raw.githubusercontent.com/catecash/.github/main/assets/catecash-banner.webp" alt="Cate Cash illustrated banknote banner with a smiling cat" width="100%">
  </a>

  <h1>doge &lt; cate cash &gt; coin</h1>

  <p><strong>A live, mineable digital currency built for open participation and privacy.</strong></p>

  <p>
    <a href="https://catecash.com/"><strong>Explore the website</strong></a>
    &nbsp; · &nbsp;
    <a href="https://github.com/catecash/zebra">Explore the development fork</a>
    &nbsp; · &nbsp;
    <a href="https://github.com/orgs/catecash/projects/1">Roadmap</a>
    &nbsp; · &nbsp;
    <a href="https://github.com/catecash/.github/blob/main/docs/DEVELOPMENT_WORKFLOW.md">Developer workflow</a>
    &nbsp; · &nbsp;
    <a href="https://x.com/catecash">Follow on X</a>
  </p>
</div>

## Mainnet is live

Cate Cash mainnet mining is live.

The [Cate Cash iOS wallet is available on the App Store](https://apps.apple.com/us/app/catecash/id6838572702).

Browser extension wallet developed.

See the [public roadmap](https://github.com/orgs/catecash/projects/1) for upcoming work, including cross-chain swaps.

**Cate > Doge. Cash > Coin.**

## Cate Cash roadmap

Follow the [public roadmap board](https://github.com/orgs/catecash/projects/1) for item details. This summary mirrors the board’s statuses and refreshes daily.

<!-- ROADMAP:START -->

| Roadmap item | Status |
| --- | --- |
| iOS app and App Store approval | Done |
| Wallet gateway: Zaino reliability and exact balances | Done |
| Operations, security, and release readiness | Done |
| Catecash token design and implementation | In Progress |
| CATE-20 standing-offer DEX with native CATE payment | In Progress |
| Other wallets: Android, desktop, and browser extensions | Todo |
| Fixed-rate Catecash ↔ Solana Catecoin swap | Todo |
| Service monitoring and alerting | Todo |
| Cloud GPU mining for demand spikes | Todo |
| Network and peer health monitoring | Todo |
| Catecash mining pool | Todo |
| Wallet-signed website login and identity | Todo |
| Typed and validated node-to-node messages | Todo |
| Track pool miner addresses in known-address monitors | Todo |
| Looking for volunteer Catecash mining testers | Todo |
| Catecash iOS v1.1 approved and published | Done |
| Devnet CATE-20 creation and transfer GUI validation | Done |
| Chain consensus, supply, and independent testnet release gates | Todo |
| Wallet recovery, funded sends, and platform release evidence | Todo |
| Explorer, gateway, website, and independent service checks | Todo |
| Release build input integrity and artifact provenance | Todo |
| CATE-20 Testnet validation and creator launchpad | Todo |
| CATE to Solana USDC optional market | Todo |
| Digital asset store catalog, wallet sign-in, and checkout | Todo |
| Google Cloud and AWS deployment and failover rehearsal | Todo |
| NFT launchpad Devnet lifecycle | Todo |
| Paper wallet sticker sample and physical validation | Todo |
| iOS DEX wallet signing with wallet-owned transparent keys | Done |
| Publish catecash-marketplace developer onboarding | Todo |
| Publish catecash-storefront developer onboarding | Todo |
| Publish zingo-mobile developer onboarding without unrelated commits | Todo |
| iOS DEX native call exposure | In Progress |
| Finish Cate Cash solution architecture | In Progress |
| Finish Cate Cash solution architecture | Todo |
| iOS DEX seller flow | Done |
| Document action graph and GitHub project completion workflow | Done |
| Hard Cate Cash | Todo |
| Hard Cate Cash: select Zebra baseline and activation rule | Todo |
| Hard Cate Cash: specify independent chain identity | Todo |
| Hard Cate Cash: implement isolated Zebra network identity | Todo |
| Hard Cate Cash: agree node and wallet signing domain and replay protection | Todo |
| Hard Cate Cash: integrate Zaino, wallets, explorer, and RPC defaults | Todo |
| Hard Cate Cash: configure miners and network services | Todo |
| Hard Cate Cash: run independent multi-node testnet acceptance suite | Todo |
| Hard Cate Cash: independent review and reproducible release | Todo |
| Hard Cate Cash: publish public testnet and operator launch plan | Todo |
| Hard Cate Cash | Todo |
| Hard Cate Cash / 01 — select Zebra baseline and activation rule | Todo |
| Hard Cate Cash / 02 — specify independent chain identity | Todo |
| Hard Cate Cash / 03 — implement isolated Zebra network identity | Todo |
| Hard Cate Cash / 04 — agree node and wallet signing domain and replay protection | Todo |
| Hard Cate Cash / 05 — integrate Zaino, wallets, explorer, and RPC defaults | Todo |
| Hard Cate Cash / 06 — configure miners and network services | Todo |
| Hard Cate Cash / 07 — run independent multi-node testnet acceptance suite | Todo |
| Hard Cate Cash / 08 — independent review and reproducible release | Todo |
| Hard Cate Cash / 09 — publish public testnet and operator launch plan | Todo |

<!-- ROADMAP:END -->

## The idea

Cate Cash pairs ongoing miner rewards with Equihash proof of work and Zcash-derived privacy features. It runs as an **independent network**. Development continues in public.

## Repositories

Developer utilities use the `utility-[noun]-[verb]` naming convention, with the documented ARM exception. See the [repository naming conventions](../docs/REPOSITORY_NAMING.md). [Action Relationship Management (ARM)](https://github.com/catecash/action-relationship-management) records requirements for a future utility that expands goals into a dependency-aware tree of actions, decisions, and blockers.

## Node, token relay, DEX, and wallet

See the [conceptual architecture](../docs/ARCHITECTURE.md) for responsibilities and trust boundaries.

![Conceptual Cate Cash architecture showing an independent node, token indexer and relay, prototype DEX, and user-controlled wallet](../assets/architecture.svg)

The **node** independently validates and serves the native chain and ordinary CATE transactions. It does not depend on the indexer, DEX, or wallet, and never consults token balances to validate blocks. The open-source **token indexer** reads node chain data, interprets OP_RETURN records, excludes invalid token operations from derived balances and counts, and serves token history and indexed-tip freshness. Invalid token records remain in the raw chain transaction. The public read-only **relay API** forwards the indexer's results; it is not itself the token validator. Anyone may run an independent instance.

The **DEX** uses a chosen relay's advisory token view and node chain access to coordinate standing offers and signatures, then submits only a fully signed native transaction. The **wallet** uses the node, relay, and DEX for token trading; users decide whether to trust relay information before signing. Ordinary CATE wallet functions can still use the node when token services are unavailable. Neither DEX nor relay takes custody. A final signature binds the native payment and OP_RETURN bytes in one transaction, but the node does not validate the relay's claim that the token transfer is valid. Standing-sale support remains a local prototype, not a deployed service.

<table>
  <tr>
    <td width="33%" align="center"><img src="https://raw.githubusercontent.com/catecash/.github/main/assets/catecash-2.webp" alt="Cate Cash two denomination concept artwork" width="100%"><br><strong>Open source</strong><br>Development happens in public.</td>
    <td width="33%" align="center"><img src="https://raw.githubusercontent.com/catecash/.github/main/assets/catecash-5.webp" alt="Cate Cash five denomination concept artwork" width="100%"><br><strong>Open participation</strong><br>Mainnet mining is underway.</td>
    <td width="33%" align="center"><img src="https://raw.githubusercontent.com/catecash/.github/main/assets/catecash-10.webp" alt="Cate Cash ten denomination concept artwork" width="100%"><br><strong>Privacy</strong><br>Privacy features are part of the project.</td>
  </tr>
</table>

## Find your place in Cate Cash

You do not need to write code, own coins, or use a particular label to take part. Pick a contribution you can sustain, make it visible, and let others check it. These roles can overlap:

| Role | What you can do | A useful first contribution |
| --- | --- | --- |
| **Miner** | Run compatible Equihash mining software, verify your node is synced, and submit valid blocks. Mining adds proof of work and participates in block production; rewards are never guaranteed. | Read the [miner getting started guide](https://github.com/catecash/catecash-gpu-miner/blob/main/GETTING_STARTED.md) and report whether the documented setup works on your hardware. The pool implementation is still experimental. |
| **Node operator** | Run an independent [Cate Cash Zebra](https://github.com/catecash/zebra) instance, verify chain data yourself, maintain uptime, and share reproducible sync or peer issues. An independent, reachable peer can strengthen network resilience when public peering is available. | Check the [network status and access notes](https://catecash.com/#network-links), then document a successful sync or a specific failure with software version and logs scrubbed of secrets. |
| **Developer and reviewer** | Improve the node, wallets, explorer, indexer, tests, documentation, and build process. Review consensus and security changes carefully before they are used on mainnet. | Choose a repository from the [project map](https://catecash.com/agents/), reproduce an issue, and open a focused issue or pull request with test results. |
| **Community member, educator, or tester** | Welcome newcomers, answer questions using current documentation, translate or clarify instructions, test wallet flows, and report confusing or inaccessible steps. | Try one documented task, then submit the exact step, device or browser, expected result, and actual result where the instructions break down. Never post a seed phrase or private key. |
| **Seller or payment integrator** | Explore how to price goods or services in CATE, test payment and refund flows, and document what a customer needs to verify before paying. | Test an end-to-end flow on a supported test network and share the results. Check wallet capabilities before accepting live payments; browser wallet mainnet sending is currently disabled. |
| **Trader or market maker** | If independent venues support CATE, provide liquidity, publish clear terms, and help users understand fees, settlement, and custody risks. | Verify the venue and actual deposit, withdrawal, and settlement behavior before describing it to others. No listing, liquidity, or price is promised here. |
| **Holder** | Keep custody of your own funds, verify addresses and backups, follow release and security updates, and give feedback as a long-term user. | Test recovery with a compatible wallet before funding it. Holding CATE alone does not validate blocks or secure the network. |

People with schizophrenia or bipolar disorder, autistic people, and people with other disabilities or life experiences belong in every role above. No one has to disclose a diagnosis to participate. Choose tasks and ways of collaborating that work for you; contributions are judged by the work, not by a medical label. Clear written steps, thoughtful review, and accessible communication make the project easier for everyone to join.

## Build in public

The [Cate Cash Zebra fork](https://github.com/catecash/zebra) is part of the public source code. The [iOS wallet is available on the App Store](https://apps.apple.com/us/app/catecash/id6838572702), and a browser extension wallet has been developed. Cross-chain swaps are tracked on the public roadmap.

Cate Cash is independent and is not affiliated with or endorsed by Dogecoin, the Zcash Foundation, or Electric Coin Company. Applicable upstream licenses and attribution are preserved in the development repositories.

<p align="center">
  <a href="https://catecash.com/"><strong>catecash.com</strong></a>
  &nbsp; · &nbsp;
  <a href="https://github.com/catecash/zebra">Source code</a>
  &nbsp; · &nbsp;
  <a href="https://x.com/catecash">Updates</a>
</p>
