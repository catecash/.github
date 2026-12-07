# Cate Cash solution architecture

**Status:** Product scope and document outline for review. Sections after purpose and scope are headings for future design work, not claims that every capability is live.

## 1. Purpose and scope

### Purpose

Explain how the Cate Cash ecosystem fits together for people who use, mine, build on, sell with, and operate it. Connect the product experience to a reference architecture that guides decisions across repositories. Distinguish live behavior, local prototypes, and proposed design, and give developers and reviewers a common basis for project plans, design reviews, and release evidence.

### Scope

- **Money and privacy:** Receiving, holding, and sending CATE; restoring a wallet from a backup; and verifying payments.
- **Ways to use Cate Cash:** Mobile, desktop, browser, and paper wallets, plus AI agents. Agent-readable skills cover infrastructure setup, wallet creation, and trade execution. Test that agents can follow and orchestrate those flows with the required user permissions and confirmations. Include onboarding and accessibility for people.
- **Mining and participation:** Solo mining, pools, rewards, payouts, and independent node operation.
- **Digital tokens:** CATE-20 creation, transfers, history, and balances, plus NFTs and launchpads.
- **Digital goods:** Listing, purchasing, and delivering products such as movies, music, and other downloadable content.
- **iOS digital goods sales:** Account for [Apple's in-app purchase rules](https://developer.apple.com/app-store/review/guidelines/) and its [standard 30% commission](https://developer.apple.com/programs/whats-included) on applicable sales. Check reduced rates and regional purchase options before choosing an iOS checkout flow.
- **Trading:** DEX offers, transaction and signature coordination, and submission. Cate Cash nodes confirm the native transaction; the token indexer derives the CATE-20 result, which the relay publishes.
- **Commerce and identity:** Wallet sign-in, checkout, payment confirmation, and seller tools.
- **Operations and action:** Monitor node sync, peers, RPC health, service performance, chain integrity, and mining concentration. Use the operator-controlled action server for authorized IP blocks, temporary blocks, unblocks, and graceful server reboot requests. Monitoring reports conditions; operators decide which actions to take.
- **Discovery and trust:** The website, explorer, network status, and documentation.
- **Product quality:** Custody, security, reliability, performance, accessibility, and recovery from service failures. Aim for an intuitive, best in class experience for each user journey, including wallet setup, payments, mining, trading, and buying digital goods. Test those journeys with users and improve steps they cannot complete confidently.
- **Product maturity:** What works on Devnet, Testnet, and Mainnet, and the evidence required before broader use.

The reference architecture will show how these experiences and operations fit together across Cate Cash services, data flows, and trust boundaries. Repository-specific code and operating procedures remain in their respective repositories and are linked where needed.

## 2. Current state and target state

Identify what is running, experimental, and proposed for each product experience and network.

## 3. Requirements and constraints

Record product outcomes, user needs, network rules, platform policies, and release constraints.

## 4. Reference architecture

Define the reusable ecosystem model, dependency rules, data ownership, trust boundaries, and deployment patterns that guide Cate Cash solutions.

## 5. Cate Cash system context

Show users, sellers, miners, operators, agents, external services, and the boundaries of the Cate Cash product.

## 6. Cate Cash service architecture

Map the node, token indexer and relay, DEX, wallets, explorer, mining, website, monitoring, and action server to the product experiences they support.

## 7. Key user, agent, and operator flows

Trace wallet setup and recovery, payments, mining payouts, token activity, trades, digital goods purchases, monitoring, and authorized actions.

## 8. Data and interfaces

Describe sources of truth, transaction and token records, APIs, versions, compatibility, and data freshness.

## 9. Security and custody

Describe signing, key ownership, permissions, secret handling, platform rules, and failure boundaries.

## 10. Deployment and operations

Describe Devnet, Testnet, and Mainnet topology, service deployment, observability, backup, and recovery.

### Deployment topology

Map where Cate Cash nodes, the private token indexer and public relay API, the DEX, monitoring services, and the operator-controlled action server run on each network. Show their network connections, public and private interfaces, trust and secret boundaries, host ownership, and failure isolation. Keep monitoring and operator actions as separate paths.

## 11. Quality and release evidence

Define user experience checks, agent flow tests, reliability targets, build integrity, acceptance evidence, and promotion gates.

## 12. Open decisions and risks

Track unresolved design choices, product and platform risks, owners, and decision records.

## 13. Implementation roadmap and references

Link delivery phases and acceptance criteria to the [Catecash Roadmap](https://github.com/orgs/catecash/projects/1), the existing [conceptual architecture](ARCHITECTURE.md), and repository-specific specifications.
