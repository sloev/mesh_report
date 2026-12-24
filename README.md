# Reticulum: What Has Happened and Where It Stands

*The software, the disputes of 2025 and 2026, and the numbers behind them*

**Who wrote this:** AI did. No line here has been written by hand. The first version was generated with a large language model. Almost all of the current text was researched and written by Claude, an AI model made by Anthropic, at the request of the repository’s owner. “I” in the text means Claude. [More about how it was made](#who-wrote-what).

**Disclaimer:** This is a hobby project, not peer-reviewed research, and it can contain mistakes. It describes public events and is not meant to target anyone. For corrections, questions, or to have something about you removed, write to 873297+sloev@users.noreply.github.com or [open an issue](https://github.com/sloev/mesh_report/issues).

Reticulum is free software for building networks that do not depend on the internet. It has no central servers and no central authority that hands out addresses. Each identity is a cryptographic key pair, and ordinary packets do not carry a source address. It runs over LoRa radio, packet radio, serial lines, WiFi, Ethernet, TCP, and I2P, and one network can mix them.

Development depends heavily on one person. In the twelve months to 23 December 2026, 97% of the commits to the main implementation came from a single author.[^repos] Several of the disputes described here concern that dependence, the software’s license, and code written with AI.

## Key Numbers

Every figure from a live source in this report carries the date it was fetched. Downloads, stars, and node counts change daily, so read each one as a snapshot.

| Measure | Value, date fetched | Notes |
|---|---|---|
| `rns` downloads from PyPI, 2026 to 22 December | 477,710<br>*23 Dec 2026* | Four times the 118,370 of all 2025. This counts downloads, not people.[^clickhouse] |
| `rns` downloads, November 2026 | 71,154<br>*23 Dec 2026* | Ranked about 14,600th of 1.07 million packages downloaded that month.[^clickhouse] |
| Share of installer downloads flagged as CI, November | 57%<br>*23 Dec 2026* | Up from 33% in July. CI means automated builds.[^clickhouse] |
| Releases of `rns` on PyPI in 2026 | 44<br>*23 Dec 2026* | The previous record was 26, in 2022.[^pypi] |
| Commits by the lead author, last 12 months | 97%<br>*23 Dec 2026* | Meshtastic and MeshCore are both at 15%.[^repos] |
| GitHub stars | 7,900<br>*23 Dec 2026* | Meshtastic firmware has 8,800; MeshCore 4,300.[^stars] |
| Public entry points listed as online | 98 of 160<br>*23 Dec 2026* | From a volunteer directory. The total number of nodes is unknown.[^directory] |

## What Reticulum Is

Meshtastic and MeshCore, the two best-known LoRa mesh projects, are ready-made: you flash firmware to a cheap radio board, pair it with a phone, and send messages. Reticulum is a networking stack that other programs are built on.

The reference implementation, RNS, was about 63,000 lines of Python on 23 December 2026.[^repos] It runs as an ordinary program, without special system privileges, and provides end-to-end encryption and routing over multiple hops. It uses X25519, Ed25519, HKDF, SHA-256/512, AES-256, and HMAC-SHA256.

The manual gives these figures:[^manual]

| Property | Documented value |
|---|---|
| Setting up an encrypted, verified link | 3 packets, 297 bytes in total |
| Keeping a link open | 0.45 bits per second (the project README says 0.44) |
| Slowest usable medium | 5 bits per second, half-duplex, 500-byte MTU |
| Maximum path length | 128 hops |
| 100 idle links on a 1,200 bit/s channel | 96% of capacity still free |

*From the manual for RNS 1.6.2, dated 2 December 2026; read 23 December 2026.*

These are the project’s own figures. I found no independent measurement of them. OpenAlex, a scholarly index, returned eight works for the phrase “reticulum network stack” on 23 December 2026, mostly preprints and working papers.[^openalex] The most direct comparison of Reticulum, Meshtastic, and MeshCore, a December 2026 working paper, is qualitative and reports no measurements.[^towers]

Programs built on it include:

- **LXMF:** encrypted messaging that stores messages and forwards them later.
- **LXST:** real-time voice and push-to-talk.
- **Nomad Network and Retipedia:** text pages and offline reading, including Wikipedia archives.
- **rngit:** Git hosting over Reticulum, with signed releases.
- **rnsh, rnx, and rncp:** remote shell, remote commands, and file transfer.
- **Phone and desktop clients:** By 23 December 2026, release files for Sideband had been downloaded about 143,000 times from GitHub, and those for Columba, a newer Android client, about 141,000 times.[^stars]

The project’s README says its creator, Mark Qvist, dedicated the protocol to the public domain in 2016.[^readme] There is no formal specification. The manual calls the Python implementation and its API reference “the only complete repository, and final authority on how Reticulum actually functions.”[^manual]

## The Disputes

### 1. The License

On 15 April 2025, Qvist added two restrictions to the reference license: no use in systems designed to purposefully harm humans, and no use in creating AI or machine-learning training datasets.[^license]

This is where the software is packaged:

| Channel | Status |
|---|---|
| Debian | Never entered the archive under this effort. On 20 May 2025 the volunteer packager gave up bug #1101959, calling the new license “only admissible in ‘non-free’”.[^debian] |
| Alpine | `py3-rns` sits in `edge/testing` at 1.0.0, last built in March 2026. The current release is 1.6.2.[^alpine] |
| Arch (AUR) | A user-maintained `python-rns` is current at 1.6.2, with 3 votes.[^aur] |
| F-Droid | Neither Sideband nor Columba is in the main index. Three third-party apps that mention Reticulum are.[^fdroid] |
| PyPI | Current, and the main distribution route.[^pypi] |

*Package status checked 23 December 2026.*

The Alpine version, 1.0.0, is older than the April 2026 fix for a security flaw described below.

Whether the license conflicts with the GPL is disputed. Contributors argued in April 2025 that combining the two violates one or the other; Qvist replied, “No, that’s incorrect. You can do that just fine.”[^discussion790] The protocol is in the public domain, but the only complete implementation, by the manual’s own description, has the restricted license.

Other projects have adopted the license. Reticulum-Go moved to it on 19 September 2026, and rsReticulum and rns-rs also ship under it.[^golicense][^repos]

### 2. The “Carrier Switch” and Other Implementations

On 28 December 2025, after RNS 1.0.0, Qvist announced the “Carrier Switch”: GitHub became a read-only mirror, and support, issue responses, and public discussion ended. “This is not a temporary break,” he wrote.[^carrier]

Development continued. Qvist has made more commits in 2026 than in any earlier year, including 357 in May (counted 23 December 2026). He also still posts on the community forum.[^repos]

![Column chart of Mark Qvist's monthly commits to Reticulum from 2024 to November 2026. Most months before the December 2025 Carrier Switch are under 100. The peak is 357 in May 2026.](assets/qvist-commits.svg)

There are other implementations in Rust, C++, Go, Zig, and JavaScript. These are some of them, next to the original:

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

Most of these projects also depend on one person.

![Bar chart of the busiest author's share of commits over 12 months. Seven Reticulum implementations range from 56% to 99%. Meshtastic firmware and MeshCore are both at 15%.](assets/maintainer-concentration.svg)

**rsReticulum** follows the Python version closely. Its v1.6.0 of 16 December 2026 follows Python RNS 1.6.2, and v1.6.1 came three days later.[^rsreticulum]

**Prns** has caused the most argument. In September 2026, Qvist criticized it in a manual chapter, *Brandolini’s Reference*, and a forum post, *A gentle look at Prns*.[^brandolini][^gentle] I checked some of his claims against the repository as it stood on 23 December 2026:

| Claim by Qvist | What the repository shows |
|---|---|
| 3,374 commits from 26 May to 12 September, 96.4% from one account | 3,356 commits, 97% from one author. Consistent. |
| 636,226 lines of Rust | 635,246 by line count. Consistent. |
| A commit hook blocks AI-attribution trailers | True. The stated reason is “the committer owns the commit”. |
| The license file carries no RNS copyright notice | Still true. The README does credit and link RNS. |
| The “89×” benchmark used a crippled baseline | Prns has since retested against stock, interpreted RNS 1.5.4 (see below). |

In October 2026, Prns published results against the stock, interpreted version that Qvist said was the fair comparison. The highest result was 110×, the median across 30 comparisons was 9.6×, and the lowest was 1.02× (as published on 23 December 2026). Prns itself notes that these are loopback measurements, “not promised radio or application speedups.”[^prnsbench] I found no independent test of them.

Qvist says his forum analysis was itself produced by a language model in about 35 minutes and posted “without further human oversight,” as deliberate mimicry.[^gentle] Prns’s public repository had no commits after 16 October 2026 when I fetched it on 23 December 2026.[^repos] Qvist argues that Prns is an unlawful copy. I found no court case about it.

### 3. The Developer Summit

On 18 November 2026, an organizer posting as lava invited developers to a “Reticulum Developer Summit 2026/27,” with a survey run through the critical infrastructure lab at Utrecht University and the University of Amsterdam.[^summit] Qvist said nobody had raised the idea with him first. Critics counted 6 of 9 proposed topics (67%) as governance-oriented, including “a Reticulum Foundation to manage and distribute funds for developers.”[^labthread]

Qvist said that a survey option labelled “Governance” disappeared between his first post and his attempt to screenshot it.[^summit] I found no archived copy of the survey that would settle the point.

Claims about the lab’s funding were part of the argument:

| Claim | What can be verified |
|---|---|
| Internet Society Foundation, US$250,000 | Confirmed by the funder. It is a research grant to the University of Amsterdam that **ended on 11 December 2024**, almost two years before the summit call.[^isoc] |
| Ford Foundation, US$350,000 | The lab lists Ford as a funder. I found the amount only in a forum post, not in a Ford record.[^labthread][^newsletter] |
| Open Technology Fund, AI Collaborative | Listed by the lab as funders, without amounts.[^newsletter] |
| Dutch Research Council (NWO) | Not on the lab’s own funder list.[^newsletter] |
| Money earmarked for Reticulum | None found. The invitation says there is “currently no specific funding for this research.”[^summit] |

*Funding records checked 23 December 2026.*

The same people have run hands-on Reticulum workshops in Amsterdam, The Hague, Utrecht, and Linz.[^newsletter] Qvist called that work “perfectly awesome, and incredibly helpful”; his objection was to the summit’s topics.[^labthread] On 21 November 2026, he wrote: “I’ll go see if I can find a rock to stare at.”[^labthread]

### 4. Companies and a Token

**Beechat** builds a commercial, MIT-licensed Rust stack for its Kaonic tactical radio. It was one of 150 companies chosen from more than 3,600 applicants for NATO’s DIANA 2026 accelerator, and in June 2026 it announced a collaboration with Savox.[^diana][^savox] Both facts come from company announcements. Users have reported serious bugs in the open-source stack and slow review of fixes.[^beechatbugs] The reference license forbids use in systems designed to harm people, but Beechat’s stack is a separate implementation under the MIT license.

**Ratspeak** launched $RATSPEAK on Base in May 2026, with a fixed supply of 100 billion, according to its page on 23 December 2026. Linked holders get perks such as a larger offline inbox.[^ratspeak] The operators of rns.moscow object that priority access for a tradeable token “brings back exactly that ‘landlord’” (translated from Russian).[^moscow] Ratspeak says the software stays free and “will never be gated behind a token paywall.”[^ratspeak]

Ratspeak’s developer defidude also found the decompression-bomb flaw fixed in RNS 1.1.9.[^changelog]

## Security

Two serious flaws were fixed in 2026:

| Release | Date | Flaw |
|---|---|---|
| RNS 1.1.9 | 22 April 2026 | A crafted BZ2 archive could exhaust memory and crash the receiving process.[^changelog] |
| RNS 1.3.9 | 19 July 2026 | Remote code execution without authentication in `rnsh`, probably in every earlier version. Fixed about nine hours after Qvist learned of it.[^rnsh] |

One user said they built a working exploit for the second flaw within two days, using an open-weights language model on the public git history.[^rnsh]

On 23 December 2026, neither flaw had an entry under `rns` in the OSV vulnerability database, so automated scanners that rely on it will not warn anyone still running an old version.[^osv] I found no published external security audit. A document that calls itself one circulated in June 2026 and was dismissed by the maintainers as machine-generated, though the forum’s admin conceded it contained “some valid criticisms.”[^audit]

Meshtastic has also had a serious flaw: some vendors’ flashing procedures produced duplicate private keys. That one was given a public identifier, CVE-2025-52464.[^meshtasticcve]

## Usage and Testing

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

Part of the recent growth is automated. Between July and November 2026, installs flagged as CI doubled while the rest fell by a quarter.

![Grouped column chart of rns downloads by installers from July to November 2026. Downloads flagged as CI rise from 16,600 to 34,100 while the rest fall from 34,200 to 26,000.](assets/rns-automation.svg)

In the 30 days to 21 December 2026, `rns` was downloaded 70,174 times (fetched 23 December 2026). Installers flagged as CI made up 43%, other installer runs 34%, and mirrors, browsers, and unidentified clients the remaining 23%. Even the 23,908 unflagged installs are an upper bound on human activity, since containers and scripts often go unflagged.[^clickhouse]

**Rust** packages are downloaded far less. By 23 December 2026, the most-downloaded crate had 6,820 downloads over its lifetime, about three days of `rns` traffic on PyPI:

| Crate family | Crates | Downloads, all time | Downloads, 90 days |
|---|---|---|---|
| LXMF-rs (FreeTAKTeam) | 21 | 31,355 | 13,984 |
| rns-rs and lxmf-rs (lelloman) | 12 | 15,966 | 7,497 |
| Reticulum-rs (Beechat) | 1 | 5,072 | 2,937 |
| Prns | 11 | 2,828 | 1,495 |

*Totals add up every crate in a family, so one build can count several times. Fetched 23 December 2026.*[^crates] My searches found no rsReticulum crate there. In JavaScript, `@reticulum/core` had 7,832 npm downloads in the 30 days to 21 December 2026.[^npm]

### Versions in use

RNS 1.6.2 made network stamps, a proof-of-work defence against spam, mandatory. Nodes older than 1.6 can still relay traffic but cannot communicate with nodes that enforce them.[^changelog] In the 30 days to 21 December 2026, 38% of installer downloads still fetched a version older than 1.6. Some of those may be automated builds fixed to an old version, so this does not show how many running nodes are out of date.[^clickhouse]

### Test vectors and specifications

A FOSDEM 2026 session led by Jobi Jara Kroese set out to agree on a draft specification and “an initial conformance/test-vector plan.”[^fosdem] As of 23 December 2026, I found no widely used conformance test suite. The reference repository has unit tests, but they test the Python code, not other implementations. Community efforts like thatSFguy/reticulum-specifications (132 commits from May 2026 to 23 December 2026) document the protocol unofficially.[^repos] Qvist’s position is: “The reference implementation is the specification.”[^summit]

### Active nodes

Nobody knows how many Reticulum nodes exist, because the network has no central list. Two partial figures are a volunteer directory with 98 public entry points online on 23 December 2026, and Qvist’s remark that one backbone node held over 800 inbound connections on 11 November 2026, about 550 of which he judged to be an attack.[^directory][^sausage]

## The Forum

Much of the public discussion happens on rns.recipes. On 23 December 2026, its six boards held 534 threads (General 188, Help 170, Showcase 74, Off-topic 56, Regional 27, Build Guides 19) and roughly 3,900 replies.[^forum] The five threads with the most replies were:

| Thread | Started by | Replies |
|---|---|---|
| The slopware scrapers have arrived | Mark | 93 |
| Introducing PRNs | KenAKAFrosty | 87 |
| Forum improvements | LinuxinaBit | 65 |
| RNS 1.6.0 released | Mark | 58 |
| Reticulum Developer Summit 2026/27 | lava | 57 |

*Reply counts on 23 December 2026.*

From the threads I read:

- **Tone:** My impression, not a measurement, is that arguments often turn sarcastic or hostile. The [Prns announcement](https://rns.recipes/forum/off-topic/introducing-prns-high-performance-reticulum-built-to-run-on-any-device-and-how-you-can-help) and the [summit invitation](https://rns.recipes/forum/general/reticulum-developer-summit-202627) are both locked.
- **One member’s goodbye:** On 23 December 2026, Mees electronics announced they were leaving the forum. They had “met many nice people”, but wrote that “the way a small but active group on this forum communicates does not align with my philosophy.” They said they dislike AI as much as many others there, and added: “But I also think that everybody deserves respect”. They still called Reticulum “awesome”.[^mees] This is one person’s view.
- **Spam and version 1.6:** In November 2026, one of Qvist’s interfaces filtered 50.44 MB of traffic against 787 KB of useful data (posted 15 November 2026).[^tsunami] That is one interface, not the whole network. At least one user has since [reported timeouts](https://rns.recipes/forum/help/log-error-stamp-generation-timeout) when generating the new stamps.

On Hacker News, Reticulum discussions reached 349 points in January 2026 and 232 in August, and a comparison of all three mesh systems reached 377 in May (scores on 23 December 2026).[^hn]

## Compared with Meshtastic and MeshCore

Meshtastic and MeshCore have far more visible nodes. Ready-made boards and phone apps probably explain much of that, but I have not measured it.

| Network | What was counted | Nodes |
|---|---|---|
| MeshCore | On the official map and heard within 30 days | 42,210 |
| MeshCore | On the official map in total | 79,337 |
| Meshtastic | On one public map and updated within 7 days | 21,523 |
| Reticulum | Public entry points online | 98 |

*These rows measure different things. Maps count devices that opt in or are heard by a gateway; the Reticulum figure counts internet entry points, not nodes. Fetched 23 December 2026.*[^maps][^directory]

Of the MeshCore nodes heard in the 30 days to 23 December 2026, 91% are repeaters, which relay traffic for others. MeshCore’s team claimed more than 100,000 app users in April 2026.[^split]

MeshCore has had a dispute of its own. In April 2026, MeshCore’s core team publicly split from Andy Kirby, accusing him of filing for the MeshCore trademark without telling them and of not disclosing extensive use of AI-generated code.[^split] By July the team put the cost of contesting the UK and EU filings at around US$18,000 and said it had already spent more than US$15,000.[^savemeshcore] This is the team’s account; I found no detailed public reply from Kirby and no reported outcome.

The number of contributors also differs. In the year to 23 December 2026, MeshCore had 199 commit authors and Meshtastic 175. Reticulum had six.[^repos]

I also tried to compare the tone of the three communities. Three AI models read 391 GitHub comments from 2025, and together they judged none to be an attack on a person. But the models agreed too little for a comparison, and the Reticulum comments came from only 18 people. So I cannot say whether one community is harsher than another. Forums were not part of this test. The [full result](https://github.com/sloev/mesh_report/blob/main/study/RESULTS_GITHUB.md) lists its limits.

## What Might Happen Next

This section is my opinion. The last column lists signs that anyone can check.

| Possibility | What it looks like | Sign to watch for |
|---|---|---|
| **Slow drift** (most likely, in my view) | Implementations update at different speeds and gradually stop working together | The share of installs older than 1.6 stays above a third by mid-2027 |
| **Outside control** | A foundation or vendor becomes the practical authority | Funding or a specification is announced without the reference author |
| **Development stops** | The main author stops, with no one ready to take over | Three months without a commit, in a project with six commit authors in the year to 23 December 2026 |

Some things would help: shared test vectors, public identifiers for security flaws, an independent audit, and a plan for who takes over if the main author stops.

## Method and Limits

### Who wrote what

- **First version (23 December 2026):** committed by the repository’s owner, who says it was generated with a large language model. It listed no sources.
- **Every version since:** researched, written, and committed by Claude. The owner asked for the changes and chose the direction, such as adding statistics, dates, and plainer language.
- **Charts, scripts, and this website:** also made with AI.
- **Checking:** Claude checked claims against the sources listed below. Some general descriptions have no source note. No human expert has reviewed it. AI can misread sources, so follow the links before relying on a claim.
- **Every edit** is in the [change history](https://github.com/sloev/mesh_report/commits/main/README.md), and “Show changes” on the website marks them in the text.

### How the numbers were collected

- **Dates:** All live sources were fetched on 23 December 2026. “Fetched” is when I took the number; a period such as “November 2026” is what the number covers.
- **Package data** comes from the public PyPI download log, crates.io, and npm. The figures can be regenerated with `scripts/collect_data.py`, and the results are in the [data folder](https://github.com/sloev/mesh_report/tree/main/data).
- **Repository data** was computed from full clones on 23 December 2026. Author shares exclude merge commits and combine obvious aliases. Commit counts measure activity, not quality, and AI-assisted work inflates them.
- **LXMF-rs** is missing from the author comparison because its history includes commits imported from Qvist’s LXMF.
- **Forum evidence** shows what people said, not whether it is true. Vocal posters are not a sample of users.
- **Vendor and project claims** are attributed to whoever made them. I did not test any hardware or benchmark.

### Corrections

- Uncited claims from the first version were removed: that unnamed critics call the license contradictory, that Qvist worked unpaid and almost alone for a decade, and that messages fail to arrive after version 1.6.
- Debian did not flag an existing package as non-free. A volunteer abandoned an attempt to package it.
- The Prns benchmark no longer rests on the baseline Qvist criticized.
- The Internet Society Foundation grant is confirmed by the funder, and ended in 2024.
- The summit invitation is dated 18 November 2026. The critical thread followed on 20 November.
- A claim that Qvist had dismissed Beechat’s stack, and one about a decommissioned testnet, were removed because I could not find a source.

---

*Disputed claims are attributed to the people who made them.*

[^repos]: Computed from full clones of each public repository on 23 December 2026. See [repo_activity.csv](https://github.com/sloev/mesh_report/blob/main/data/repo_activity.csv) and [qvist_commits_monthly.csv](https://github.com/sloev/mesh_report/blob/main/data/qvist_commits_monthly.csv).
[^clickhouse]: PyPI download log, queried through [ClickHouse’s public dataset](https://clickpy.clickhouse.com/dashboard/rns). Queries are in [collect_data.py](https://github.com/sloev/mesh_report/blob/main/scripts/collect_data.py). As a cross-check, [PyPI Stats](https://pypistats.org/packages/rns) reports 57,633 downloads in the last month with mirrors excluded. Fetched 23 December 2026.
[^pypi]: [rns on PyPI](https://pypi.org/project/rns/#history), release history. Fetched 23 December 2026.
[^stars]: GitHub stars and release downloads as reported by [Shields.io](https://shields.io/) for [Reticulum](https://github.com/markqvist/Reticulum), [Meshtastic firmware](https://github.com/meshtastic/firmware), [MeshCore](https://github.com/meshcore-dev/MeshCore), [Sideband](https://github.com/markqvist/Sideband), and [Columba](https://github.com/torlando-tech/columba). Rounded. Fetched 23 December 2026.
[^directory]: [Reticulum Interface Directory](https://directory.rns.recipes/), user-submitted interfaces. Fetched 23 December 2026.
[^readme]: Reticulum, [README](https://github.com/markqvist/Reticulum/blob/master/README.md). Read 23 December 2026.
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
[^mees]: Mees electronics, [It is time to say goodbye](https://rns.recipes/forum/off-topic/it-is-time-to-say-goodbye), 23 December 2026. Read 23 December 2026. [Screenshot of the post](assets/mees-electronics-goodbye-2026-12-23.png). The thread was no longer available when checked again at 22:11 UTC the same day. I do not know who removed it or why.
[^hn]: Hacker News, [January](https://news.ycombinator.com/item?id=46686273), [May](https://news.ycombinator.com/item?id=48299638), and [August](https://news.ycombinator.com/item?id=49325061) 2026. Fetched 23 December 2026.
[^maps]: [MeshCore map](https://map.meshcore.dev/) and [Meshtastic map by Liam Cottle](https://meshtastic.liamcottle.net/), counted from their public APIs. Fetched 23 December 2026.
[^split]: MeshCore, [The split](https://blog.meshcore.io/2026/04/23/the-split), 23 April 2026. Read 23 December 2026.
[^savemeshcore]: MeshCore, [Help us save MeshCore](https://blog.meshcore.io/2026/07/04/help-us-save-meshcore), 4 July 2026. Read 23 December 2026.
