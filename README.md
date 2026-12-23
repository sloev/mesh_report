# A Protocol Built to Survive Everything Except Its Own Community

*Inside Reticulum: the cryptography-first networking stack that can run without the internet—and the very human fight over who gets to steer it*

This report is researched and written with the help of large language models (LLMs). Its sources are listed at the end, every edit is visible, and [corrections are welcome](https://github.com/sloev/mesh_report/issues).

Reticulum is built on a disarmingly simple premise: what if a network didn’t need anyone’s permission to exist?

No IP addresses handed out by regional registries. No central servers. No mandatory internet backbone, and no kill switch. Every identity on a Reticulum network is a cryptographic keypair; ordinary packets carry no source address; and the protocol itself is indifferent to what carries it. LoRa radio, packet radio, serial lines, WiFi, Ethernet, TCP tunnels, and I2P can all be stitched together into a single encrypted mesh. As its documentation puts it: “Reticulum is not one network. It is a tool for building thousands of networks.”

On paper, it is one of the most ambitious pieces of independent networking infrastructure built in the last decade. In practice, by late 2026, Reticulum has become a case study in a much older, much messier problem: you can engineer a protocol to survive the loss of every central server, and still leave it dependent on one person. In the twelve months to 23 December 2026, 97% of the commits to its reference implementation came from a single author.[^repos]

## The Numbers at a Glance

Every figure from a live source in this report carries the date it was fetched. Downloads, stars, and node counts change daily, so read each one as a snapshot.

| Measure | Value, date fetched | What it does and doesn’t show |
|---|---|---|
| `rns` downloads from PyPI, 2026 to 22 December | 477,710<br>*23 Dec 2026* | Four times the 118,370 of all 2025. Downloads, not people.[^clickhouse] |
| `rns` downloads, November 2026 | 71,154<br>*23 Dec 2026* | Ranked about 14,600th of 1.07 million packages downloaded that month.[^clickhouse] |
| Share of installer downloads flagged as CI, November | 57%<br>*23 Dec 2026* | Up from 33% in July. More than half is automation.[^clickhouse] |
| Releases of `rns` on PyPI in 2026 | 44<br>*23 Dec 2026* | The previous record was 26, in 2022.[^pypi] |
| Commits by the lead author, last 12 months | 97%<br>*23 Dec 2026* | Meshtastic and MeshCore are both at 15%.[^repos] |
| GitHub stars | 7,900<br>*23 Dec 2026* | Meshtastic firmware has 8,800; MeshCore 4,300.[^stars] |
| Public entry points listed as online | 98 of 160<br>*23 Dec 2026* | A volunteer directory, not a census of nodes.[^directory] |

## The Architecture of Independence

Most “off-grid” radio projects—most famously Meshtastic and, more recently, MeshCore—are designed as products. You buy a cheap LoRa board, flash the firmware, pair it to your phone, pick your region, and start texting.

Reticulum is not a product; it is a networking stack—closer to a language than an app. Running in user space (no special kernel privileges required), the reference implementation (RNS, about 63,000 lines of Python on 23 December 2026[^repos]) builds end-to-end encrypted, multi-hop routing using established primitives: X25519 key exchange, Ed25519 signatures, HKDF, SHA-256/512, AES-256, and HMAC-SHA256, with a pure-Python fallback for portability.

The documented overheads are small enough for very slow radio:[^manual]

| Property | Documented value |
|---|---|
| Setting up an encrypted, verified link | 3 packets, 297 bytes in total |
| Keeping a link open | 0.45 bits per second (the project README says 0.44) |
| Slowest usable medium | 5 bits per second, half-duplex, 500-byte MTU |
| Maximum path length | 128 hops |
| 100 idle links on a 1,200 bit/s channel | 96% of capacity still free |

*From the manual for RNS 1.6.2, dated 2 December 2026; read 23 December 2026.*

These are the project’s own figures. I found no independent measurement of them. OpenAlex, a scholarly index, returned eight works for the phrase “reticulum network stack” on 23 December 2026, mostly preprints and working papers.[^openalex] The most direct comparison of Reticulum, Meshtastic, and MeshCore, a December 2026 working paper, is qualitative and reports no measurements.[^towers]

On top of that stack sits a surprisingly broad ecosystem of tools:

- **LXMF:** Encrypted, store-and-forward messaging designed for intermittent, ultra-low-bandwidth links.
- **LXST:** Real-time voice, push-to-talk, and telephony (constrained by radio bandwidth).
- **Nomad Network & Retipedia:** Decentralized, text-based browsing and offline knowledge hosting (including full Wikipedia .zim archives).
- **rngit:** Distributed Git hosting and collaboration directly over Reticulum, complete with signed release manifests.
- **Remote administration:** Utilities like rnsh (remote shell), rnx (remote execution), and rncp (file transfer) built to operate over slow, unreliable links.
- **Phone and desktop clients:** By 23 December 2026, release files for Sideband had been downloaded about 143,000 times from GitHub, and those for Columba, a newer Android client, about 141,000 times.[^stars]

In 2016, creator Mark Qvist dedicated the protocol itself to the public domain. For roughly a decade, he built almost all of it alone—unpaid by any corporate sponsor or foundation—alongside the Zen of Reticulum, which rejects “landlord” infrastructure and privileged network positions. Yet there is no formal RFC or specification: the manual calls the Python implementation and its API reference “the only complete repository, and final authority on how Reticulum actually functions.”[^manual]

## The Four Fractures

### 1. The License Split

On 15 April 2025, Qvist added two restrictions to the reference license: no use in systems designed to purposefully harm humans, and no use in creating AI or machine-learning training datasets.[^license]

The packaging fallout is on the record:

| Channel | Status |
|---|---|
| Debian | Never entered the archive under this effort. On 20 May 2025 the volunteer packager gave up bug #1101959, calling the new license “only admissible in ‘non-free’”.[^debian] |
| Alpine | `py3-rns` sits in `edge/testing` at 1.0.0, last built in March 2026. The current release is 1.6.2.[^alpine] |
| Arch (AUR) | A user-maintained `python-rns` is current at 1.6.2, with 3 votes.[^aur] |
| F-Droid | Neither Sideband nor Columba is in the main index. Three third-party apps that mention Reticulum are.[^fdroid] |
| PyPI | Current, and the main distribution route.[^pypi] |

*Package status checked 23 December 2026.*

Alpine shows what a stalled package costs in practice. Version 1.0.0 predates the April 2026 fix for a critical security flaw described below.

Whether the license conflicts with the GPL is disputed. Contributors argued in April 2025 that combining the two violates one or the other; Qvist replied, “No, that’s incorrect. You can do that just fine.”[^discussion790] Critics also see a structural contradiction: a public-domain protocol paired with a restricted reference implementation functions like a single-vendor bottleneck one layer down.

The license has nonetheless gained adopters. Reticulum-Go moved to it on 19 September 2026, and rsReticulum and rns-rs also ship under it.[^golicense][^repos]

### 2. The “Carrier Switch,” Ports, and Repo Forensics

On 28 December 2025, after RNS 1.0.0, Qvist announced the “Carrier Switch”: GitHub became a read-only mirror, and support, issue responses, and public discussion ended. “This is not a temporary break,” he wrote.[^carrier]

It was a withdrawal from the public, not from the code. He has since made more commits in one year than in any before it, 357 of them in May 2026 alone, and he still posts regularly on the community forum (commits counted 23 December 2026).[^repos]

![Column chart of Mark Qvist's monthly commits to Reticulum from 2024 to November 2026. Most months before the December 2025 Carrier Switch are under 100. The peak is 357 in May 2026.](assets/qvist-commits.svg)

Alternative implementations multiplied, in Rust, C++, Go, Zig, and JavaScript. The most visible ones look like this:

| Project | Language | License | First commit | Commits, 12 months | Busiest author |
|---|---|---|---|---|---|
| Reticulum (reference) | Python | Reticulum License | May 2016 | 1,160 | 97% |
| microReticulum | C++ | Apache 2.0 | Oct 2023 | 158 | 82% |
| Reticulum-rs (Beechat) | Rust | MIT | Jul 2024 | 145 | 56% |
| Reticulum-Go | Go | Reticulum License | Dec 2024 | 1,507 | 99% |
| rns-rs | Rust | Reticulum License | Feb 2026 | 2,791 | 97% |
| rsReticulum (Ratspeak) | Rust | Reticulum License | May 2026 | 814 | 99% |
| Prns | Rust | MIT or Apache 2.0 | May 2026 | 3,682 | 94% |

*Non-merge commits, 23 December 2025 to 23 December 2026. Repositories fetched 23 December 2026.*[^repos]

The table complicates the usual argument. Forks are often offered as the cure for depending on one maintainer, but most of these depend on one maintainer too.

![Bar chart of the busiest author's share of commits over 12 months. Seven Reticulum implementations range from 56% to 99%. Meshtastic firmware and MeshCore are both at 15%.](assets/maintainer-concentration.svg)

**rsReticulum** tracks upstream closely. Its v1.6.0 of 16 December 2026 follows Python RNS 1.6.2, and v1.6.1 came three days later.[^rsreticulum]

**Prns is the flashpoint.** In September 2026, Qvist attacked it in a manual chapter, *Brandolini’s Reference*, and a forum post, *A gentle look at Prns*.[^brandolini][^gentle] I checked the central claims against the repository as it stood on 23 December 2026:

| Claim by Qvist | What the repository shows |
|---|---|
| 3,374 commits from 26 May to 12 September, 96.4% from one account | 3,356 commits, 97% from one author. Consistent. |
| 636,226 lines of Rust | 635,246 by line count. Consistent. |
| A commit hook blocks AI-attribution trailers | True. The stated reason is “the committer owns the commit”. |
| The license file carries no RNS copyright notice | Still true. The README does credit and link RNS. |
| The “89×” benchmark used a crippled baseline | Prns has since retested against stock, interpreted RNS 1.5.4 (see below). |

That retest matters, because the critique is often repeated without it. In October 2026, Prns published results against the stock, interpreted version that Qvist said was the fair comparison. The peak went up, to 110×, while the median across 30 comparisons is 9.6× and the lowest is 1.02× (as published on 23 December 2026). Prns itself notes that these are loopback measurements, “not promised radio or application speedups.”[^prnsbench] No third party appears to have reproduced them.

Two further facts deserve weight. Qvist says his forum analysis was itself produced by a language model in about 35 minutes and posted “without further human oversight,” as deliberate mimicry.[^gentle] And Prns’s public repository had no commits after 16 October 2026 when I fetched it on 23 December 2026.[^repos] Whether it is an unlawful derivative, as Qvist argues, is a legal question no court has considered.

### 3. Governance vs. Independence

On 18 November 2026, an organizer posting as lava invited developers to a “Reticulum Developer Summit 2026/27,” with a survey run through the critical infrastructure lab at Utrecht University and the University of Amsterdam.[^summit] Qvist said nobody had raised the idea with him first. Critics counted 6 of 9 proposed topics (67%) as governance-oriented, including “a Reticulum Foundation to manage and distribute funds for developers.”[^labthread]

Qvist said that a survey option labelled “Governance” disappeared between his first post and his attempt to screenshot it.[^summit] I found no archived copy of the survey that would settle the point.

On funding, the record requires tight caveats:

| Claim | What can be verified |
|---|---|
| Internet Society Foundation, US$250,000 | Confirmed by the funder. It is a research grant to the University of Amsterdam that **ended on 11 December 2024**, almost two years before the summit call.[^isoc] |
| Ford Foundation, US$350,000 | The lab lists Ford as a funder. I found the amount only in a forum post, not in a Ford record.[^labthread][^newsletter] |
| Open Technology Fund, AI Collaborative | Listed by the lab as funders, without amounts.[^newsletter] |
| Dutch Research Council (NWO) | Not on the lab’s own funder list.[^newsletter] |
| Money earmarked for Reticulum | None found. The invitation says there is “currently no specific funding for this research.”[^summit] |

*Funding records checked 23 December 2026.*

The same people have run hands-on Reticulum workshops in Amsterdam, The Hague, Utrecht, and Linz.[^newsletter] Qvist called that work “perfectly awesome, and incredibly helpful”; his objection was to the summit’s topics.[^labthread] On 21 November 2026, he signed off: “I’ll go see if I can find a rock to stare at.”[^labthread]

### 4. Commerce, Tactical Radios, and Tokens

**Beechat** builds a commercial, MIT-licensed Rust stack for its Kaonic tactical radio. It was one of 150 companies chosen from more than 3,600 applicants for NATO’s DIANA 2026 accelerator, and in June 2026 it announced a collaboration with Savox.[^diana][^savox] Both facts come from company announcements. Users have reported serious bugs in the open-source stack and slow review of fixes.[^beechatbugs] The use also sits awkwardly beside the reference license’s no-harm clause, which does not bind an independent MIT implementation.

**Ratspeak** launched $RATSPEAK on Base in May 2026, with a fixed supply of 100 billion, according to its page on 23 December 2026. Linked holders get perks such as a larger offline inbox.[^ratspeak] The operators of rns.moscow object that priority access for a tradeable token “brings back exactly that ‘landlord’” (translated from Russian).[^moscow] Ratspeak says the software stays free and “will never be gated behind a token paywall.”[^ratspeak]

The same group has also strengthened the shared code. Its developer defidude found the decompression-bomb flaw fixed in RNS 1.1.9.[^changelog]

## Security: Two Critical Fixes, No Published Audit

The conflict over governance tends to crowd out a more practical question: how well has the code been checked?

| Release | Date | Flaw |
|---|---|---|
| RNS 1.1.9 | 22 April 2026 | A crafted BZ2 archive could exhaust memory and crash the receiving process.[^changelog] |
| RNS 1.3.9 | 19 July 2026 | Remote code execution without authentication in `rnsh`, probably in every earlier version. Fixed about nine hours after Qvist learned of it.[^rnsh] |

One user said they built a working exploit for the second flaw within two days, using an open-weights language model on the public git history.[^rnsh]

On 23 December 2026, neither flaw had an entry under `rns` in the OSV vulnerability database, so automated scanners that rely on it will not warn anyone still running an old version.[^osv] I found no published external security audit. A document that calls itself one circulated in June 2026 and was dismissed by the maintainers as machine-generated, though the forum’s admin conceded it contained “some valid criticisms.”[^audit]

This is not unique to Reticulum. Meshtastic had its own serious failure in CVE-2025-52464, where vendor flashing procedures produced duplicated private keys.[^meshtasticcve] The difference is that it received a public identifier.

## Test Vectors, Downloads, and GitHub Activity: What’s Actually Measurable

One reason Reticulum arguments loop is that telemetry is patchy. More of it exists than either side tends to cite.

### Downloads

![Column chart of monthly PyPI downloads of rns from April 2020 to November 2026. Downloads stay under 10,000 a month until late 2024, then climb to 71,154 in November 2026.](assets/rns-downloads.svg)

| Package | 2024 | 2025 | 2026 to 22 Dec |
|---|---|---|---|
| `rns` | 61,892 | 118,370 | 477,710 |
| `lxmf` | 43,025 | 78,088 | 279,270 |
| `nomadnet` | 40,032 | 50,424 | 118,378 |
| `meshtastic` | 1,607,639 | 549,675 | 929,926 |
| `meshcore` | — | 52,313 | 361,005 |

*PyPI downloads, including mirrors, through 22 December 2026. Fetched 23 December 2026.*[^clickhouse] The Meshtastic and MeshCore packages are only companion tools for devices that run separate firmware, so these rows do not compare user bases.

The growth is real, but its cause is less flattering than the curve. Between July and November 2026, installs flagged as CI doubled while the rest fell by a quarter.

![Grouped column chart of rns downloads by installers from July to November 2026. Downloads flagged as CI rise from 16,600 to 34,100 while the rest fall from 34,200 to 26,000.](assets/rns-automation.svg)

In the 30 days to 21 December 2026, `rns` was downloaded 70,174 times (fetched 23 December 2026). Installers flagged as CI made up 43%, other installer runs 34%, and mirrors, browsers, and unidentified clients the remaining 23%. Even the 23,908 unflagged installs are an upper bound on human activity, since containers and scripts often go unflagged.[^clickhouse]

**Rust** is much smaller. By 23 December 2026, the most-downloaded crate had 6,820 downloads over its lifetime, about three days of `rns` traffic on PyPI:

| Crate family | Crates | Downloads, all time | Downloads, 90 days |
|---|---|---|---|
| LXMF-rs (FreeTAKTeam) | 21 | 31,355 | 13,984 |
| rns-rs and lxmf-rs (lelloman) | 12 | 15,966 | 7,497 |
| Reticulum-rs (Beechat) | 1 | 5,072 | 2,937 |
| Prns | 11 | 2,828 | 1,495 |

*Totals add up every crate in a family, so one build can count several times. Fetched 23 December 2026.*[^crates] My searches found no rsReticulum crate there. In JavaScript, `@reticulum/core` had 7,832 npm downloads in the 30 days to 21 December 2026.[^npm]

### Version drift

RNS 1.6.2 made network stamps, a proof-of-work defence against spam, mandatory. Nodes older than 1.6 can still relay traffic but cannot communicate with nodes that enforce them.[^changelog] In the 30 days to 21 December 2026, 38% of installer downloads still fetched a version older than 1.6. That includes pinned builds, but it is the best available signal that the network is running on both sides of a compatibility break.[^clickhouse]

### Test vectors and specifications

A FOSDEM 2026 session led by Jobi Jara Kroese set out to agree on a draft specification and “an initial conformance/test-vector plan.”[^fosdem] Nearly eleven months later, on 23 December 2026, there is still no widely adopted, canonical conformance suite. The reference repository has unit tests, but they test the Python code, not other implementations. Community efforts like thatSFguy/reticulum-specifications (132 commits from May 2026 to 23 December 2026) document wire-level constants without official standing.[^repos] Qvist’s position is unchanged: “The reference implementation is the specification.”[^summit]

### Active nodes

Nobody knows how many Reticulum nodes exist, partly by design: a network that hides its participants is hard to count. The nearest proxies are a volunteer directory with 98 public entry points online on 23 December 2026, and Qvist’s remark that one backbone node held over 800 inbound connections on 11 November 2026, about 550 of which he judged to be an attack.[^directory][^sausage]

## Inside the Forums: A Short History of Tone and Content

The main hub, rns.recipes, is an active, deeply technical—and routinely combative—micro-community. On 23 December 2026, its six boards held 534 threads (General 188, Help 170, Showcase 74, Off-topic 56, Regional 27, Build Guides 19) and roughly 3,900 replies.[^forum] The five busiest threads show where the energy goes:

| Thread | Started by | Replies |
|---|---|---|
| The slopware scrapers have arrived | Mark | 93 |
| Introducing PRNs | KenAKAFrosty | 87 |
| Forum improvements | LinuxinaBit | 65 |
| RNS 1.6.0 released | Mark | 58 |
| Reticulum Developer Summit 2026/27 | lava | 57 |

*Reply counts on 23 December 2026.*

Three patterns stand out:

- **High signal, high friction:** Qvist’s *This Is Not a Teahouse* ethos sets an intentionally steep social barrier. Moderators and regulars frequently match bluntness with sarcasm or hostility, and both the Prns announcement and the follow-up summit thread ended up locked.
- **Identity paradox:** Demanding a known handle or identity hash for credibility clashes with a stack whose selling point is cryptographic unlinkability.
- **Operational fallout after 1.6:** During the November 2026 spam surge, one of Qvist’s interfaces filtered 50.44 MB of traffic against 787 KB of useful data, a 64:1 ratio on a single interface rather than a network-wide census (posted 15 November 2026).[^tsunami] Users have since reported stamp-generation timeouts and messages that fail to arrive.

Interest from outside is growing too. Reticulum discussions reached 349 points on Hacker News in January 2026 and 232 in August, and a comparison of all three mesh systems reached 377 in May (scores on 23 December 2026).[^hn]

## Why Meshtastic and MeshCore Won the Room

Meshtastic and MeshCore didn’t beat Reticulum on cryptography; they won on logistics: retail boards, presets, app-store apps, and self-organizing local clubs.

| Network | What was counted | Nodes |
|---|---|---|
| MeshCore | On the official map and heard within 30 days | 42,210 |
| MeshCore | On the official map in total | 79,337 |
| Meshtastic | On one public map and updated within 7 days | 21,523 |
| Reticulum | Public entry points online | 98 |

*These rows measure different things. Maps count devices that opt in or are heard by a gateway; the Reticulum figure counts internet entry points, not nodes. Fetched 23 December 2026.*[^maps][^directory]

Of the MeshCore nodes heard in the 30 days to 23 December 2026, 91% are repeaters: infrastructure, not people. MeshCore’s team claimed more than 100,000 app users in April 2026.[^split]

But neither rival is proof that popularity settles governance. In April 2026, MeshCore’s core team publicly split from Andy Kirby, accusing him of filing for the MeshCore trademark without telling them and of not disclosing extensive use of AI-generated code.[^split] By July the team put the cost of contesting the UK and EU filings at around US$18,000 and said it had already spent more than US$15,000.[^savemeshcore] This is the team’s account; I found no detailed public reply from Kirby and no reported outcome.

AI-written code, disputed ownership, and one person holding a key asset: the arguments are Reticulum’s, almost word for word. What differs is resilience. In the year to 23 December 2026, MeshCore had 199 commit authors and Meshtastic 175. Reticulum had six.[^repos]

## The Three Futures

Reticulum already has pieces of a smoother ramp—flasher.rns.moscow, MeshChatX, flashable hardware—waiting to be assembled without touching the wire protocol. Left unresolved, the social layer points toward one of three outcomes. The ranking is my judgment; the signals are things anyone can check.

| Future | What it looks like | Signal to watch |
|---|---|---|
| **Gradual drift** (most likely) | Ports follow upstream at different speeds and slowly stop interoperating | The share of installs older than 1.6 stays above a third by mid-2027 |
| **Institutional capture** | A foundation or vendor becomes the practical authority | Funding or a specification is announced without the reference author |
| **Reference freeze** | Development stops, with no one ready to take over | Three months without a commit, in a project with six commit authors in the year to 23 December 2026 |

The remedies are still straightforward: publish the test vectors promised at FOSDEM, assign public identifiers to security flaws, fund a triager and an independent audit separately from protocol veto power, and document succession. The code can survive almost anything; the open question is whether coordination can.

## Method and Limits

- **Dates:** All live sources were fetched on 23 December 2026. “Fetched” is when I took the number; a period such as “November 2026” is what the number covers.
- **Package data** comes from the public PyPI download log, crates.io, and npm. The figures can be regenerated with `scripts/collect_data.py`, and the results are in the [data folder](https://github.com/sloev/mesh_report/tree/main/data).
- **Repository data** was computed from full clones on 23 December 2026. Author shares exclude merge commits and combine obvious aliases. Commit counts measure activity, not quality, and AI-assisted work inflates them.
- **LXMF-rs** is missing from the author comparison because its history includes commits imported from Qvist’s LXMF.
- **Forum evidence** shows what people said, not whether it is true. Vocal posters are not a sample of users.
- **Vendor and project claims** are attributed to whoever made them. I did not test any hardware or benchmark.

### Corrected in this edition

- Debian did not flag an existing package as non-free. A volunteer abandoned an attempt to package it.
- The Prns benchmark no longer rests on the baseline Qvist criticized.
- The Internet Society Foundation grant is confirmed by the funder, and ended in 2024.
- The summit invitation is dated 18 November 2026. The critical thread followed on 20 November.
- A claim that Qvist had dismissed Beechat’s stack, and one about a decommissioned testnet, were removed because I could not find a source.

---

*This essay is an analysis of the Reticulum ecosystem and its community. Contested claims are attributed, and measurements that could not be verified are identified as such.*

[^repos]: Computed from full clones of each public repository on 23 December 2026. See [repo_activity.csv](https://github.com/sloev/mesh_report/blob/main/data/repo_activity.csv) and [qvist_commits_monthly.csv](https://github.com/sloev/mesh_report/blob/main/data/qvist_commits_monthly.csv).
[^clickhouse]: PyPI download log, queried through [ClickHouse’s public dataset](https://clickpy.clickhouse.com/dashboard/rns). Queries are in [collect_data.py](https://github.com/sloev/mesh_report/blob/main/scripts/collect_data.py). As a cross-check, [PyPI Stats](https://pypistats.org/packages/rns) reports 57,633 downloads in the last month with mirrors excluded. Fetched 23 December 2026.
[^pypi]: [rns on PyPI](https://pypi.org/project/rns/#history), release history. Fetched 23 December 2026.
[^stars]: GitHub stars and release downloads as reported by [Shields.io](https://shields.io/) for [Reticulum](https://github.com/markqvist/Reticulum), [Meshtastic firmware](https://github.com/meshtastic/firmware), [MeshCore](https://github.com/meshcore-dev/MeshCore), [Sideband](https://github.com/markqvist/Sideband), and [Columba](https://github.com/torlando-tech/columba). Rounded. Fetched 23 December 2026.
[^directory]: [Reticulum Interface Directory](https://directory.rns.recipes/), user-submitted interfaces. Fetched 23 December 2026.
[^manual]: [Understanding Reticulum](https://reticulum.network/manual/understanding.html) and [What is Reticulum?](https://reticulum.network/manual/whatis.html), Reticulum manual. Read 23 December 2026.
[^openalex]: [OpenAlex search](https://api.openalex.org/works?search=%22reticulum%20network%20stack%22) for the exact phrase. Fetched 23 December 2026.
[^towers]: Zachary Perlman, [When the Towers Go Down](https://doi.org/10.5281/zenodo.25263619), working paper, 15 December 2026. Read 23 December 2026.
[^license]: [License history](https://github.com/markqvist/Reticulum/commits/master/LICENSE) and [current text](https://github.com/markqvist/Reticulum/blob/master/LICENSE). Read 23 December 2026.
[^debian]: Antoine Beaupré, [message to Debian bug #1101959](https://www.mail-archive.com/debian-bugs-dist@lists.debian.org/msg2038537.html), 20 May 2025. Read 23 December 2026.
[^alpine]: [py3-rns](https://pkgs.alpinelinux.org/packages?name=py3-rns), Alpine Linux packages. Fetched 23 December 2026.
[^aur]: [python-rns](https://aur.archlinux.org/packages/python-rns), Arch User Repository. Fetched 23 December 2026.
[^fdroid]: Search of the [F-Droid main repository index](https://f-droid.org/repo/index-v2.json). Fetched 23 December 2026.
[^discussion790]: [License change](https://github.com/markqvist/Reticulum/discussions/790), GitHub discussion #790, April 2025. Read 23 December 2026.
[^golicense]: [Reticulum-Go is now licensed under the Reticulum License](https://rns.recipes/forum/general/reticulum-go-is-now-licensed-under-the-reticulum-license), 19 September 2026. Read 23 December 2026.
[^carrier]: Mark Qvist, [Carrier Switch](https://unsigned.io/articles/2025_12_28_Carrier_Switch.html), 28 December 2025. Read 23 December 2026.
[^rsreticulum]: [rsReticulum releases](https://github.com/ratspeak/rsReticulum/releases) and README. Read 23 December 2026.
[^brandolini]: Mark Qvist, [Brandolini’s Reference](https://reticulum.network/manual/brandolinis.html), Reticulum manual, Addendum A. Read 23 December 2026.
[^gentle]: Mark Qvist, [A gentle look at Prns](https://rns.recipes/forum/general/a-gentle-look-at-prns), September 2026. Read 23 December 2026.
[^prnsbench]: Prns, [README](https://github.com/KenAKAFrosty/Prns#readme) and [benchmark method](https://github.com/KenAKAFrosty/Prns/blob/main/benchmarks/README.md). Read 23 December 2026.
[^summit]: [Reticulum Developer Summit 2026/27](https://rns.recipes/forum/general/reticulum-developer-summit-202627), forum thread from 18 November 2026. Read 23 December 2026.
[^labthread]: [On the CriticalInfraLab’s invitation](https://rns.recipes/forum/general/on-the-criticalinfralabs-invitation-to-a-reticulum-developer-summit), forum thread from 20 November 2026. Read 23 December 2026.
[^isoc]: [The critical infrastructure lab](https://www.isocfoundation.org/project/the-critical-infrastructure-lab/), Internet Society Foundation. Read 23 December 2026.
[^newsletter]: [Critical infrastructure newsletter 5](https://www.criticalinfralab.net/2026/04/critical-infrastructure-newsletter-5/), April 2026. Read 23 December 2026.
[^diana]: Beechat, [Beechat joins NATO DIANA 2026 cohort](https://beechat.network/2025/12/10/securing-the-future-of-connectivity-beechat-joins-nato-diana-2026-cohort/), 10 December 2025. Read 23 December 2026.
[^savox]: Savox, [Savox and Beechat collaborate to extend MissionCore](https://www.savox.com/news/savox-communications-and-beechat-network-systems-collaborate-to-extend-missioncor), June 2026. Read 23 December 2026.
[^beechatbugs]: [Don’t depend on BeechatNetworkSystems’s reticulum-rs yet](https://rns.recipes/forum/general/dont-depend-on-beechatnetworksystemss-reticulum-rs-yet), forum thread, May 2026. Read 23 December 2026.
[^ratspeak]: [Community Token](https://ratspeak.org/community.html), Ratspeak. Read 23 December 2026.
[^moscow]: [RNS.MOSCOW](https://rns.moscow/), in Russian. Read 23 December 2026.
[^changelog]: [Reticulum changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md), entries for 1.1.9, 1.6.0, and 1.6.2. Read 23 December 2026.
[^rnsh]: [Critical security update: RNS 1.3.9](https://rns.recipes/forum/general/critical-security-update-rns-139-fixes-severe-rnsh-security-flaw), forum thread, July 2026. Read 23 December 2026.
[^osv]: [OSV search for rns](https://osv.dev/list?q=rns&ecosystem=PyPI). The API returned no records. Fetched 23 December 2026.
[^audit]: [Anyone read this reticulum audit?](https://rns.recipes/forum/general/anyone-read-this-reticulum-audit), forum thread, June 2026. Read 23 December 2026.
[^meshtasticcve]: [GHSA-gq7v-jr8c-mfr7](https://github.com/meshtastic/firmware/security/advisories/GHSA-gq7v-jr8c-mfr7), Meshtastic advisory. Read 23 December 2026.
[^crates]: [crates.io](https://crates.io/search?q=reticulum) API. Per-crate figures are in [crates.csv](https://github.com/sloev/mesh_report/blob/main/data/crates.csv). Fetched 23 December 2026.
[^npm]: [@reticulum/core](https://www.npmjs.com/package/@reticulum/core) on npm, 22 November to 21 December 2026. Fetched 23 December 2026.
[^fosdem]: [The Future of Reticulum](https://fosdem.org/2026/schedule/event/NEN89E-future-of-reticulum/), FOSDEM 2026, 1 February 2026. Read 23 December 2026.
[^sausage]: Mark Qvist, [Spam & Sausage Attack](https://rns.recipes/forum/general/spam-sausage-attack), 11 November 2026. Read 23 December 2026.
[^forum]: [rns.recipes forum](https://rns.recipes/forum), board counters and thread listings. Fetched 23 December 2026.
[^tsunami]: Mark Qvist, [Spam Tsunamis & Filtering Improvements](https://rns.recipes/forum/general/spam-tsunamis-filtering-improvements), 15 November 2026. Read 23 December 2026.
[^hn]: Hacker News, [January](https://news.ycombinator.com/item?id=46686273), [May](https://news.ycombinator.com/item?id=48299638), and [August](https://news.ycombinator.com/item?id=49325061) 2026. Fetched 23 December 2026.
[^maps]: [MeshCore map](https://map.meshcore.dev/) and [Meshtastic map by Liam Cottle](https://meshtastic.liamcottle.net/), counted from their public APIs. Fetched 23 December 2026.
[^split]: MeshCore, [The split](https://blog.meshcore.io/2026/04/23/the-split), 23 April 2026. Read 23 December 2026.
[^savemeshcore]: MeshCore, [Help us save MeshCore](https://blog.meshcore.io/2026/07/04/help-us-save-meshcore), 4 July 2026. Read 23 December 2026.
