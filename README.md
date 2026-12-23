# A Protocol Built to Survive Everything Except Its Own Community (v2)

*Inside Reticulum: the cryptography-first networking stack that can run without the internet—and the very human fight over who gets to steer it*

Reticulum is built on a disarmingly simple premise: what if a network didn’t need anyone’s permission to exist?

No IP addresses handed out by regional registries. No central servers. No mandatory internet backbone, and no kill switch. Every identity on a Reticulum network is a cryptographic keypair; ordinary packets carry no source address; and the protocol itself is indifferent to what carries it. LoRa radio, packet radio, serial lines, WiFi, Ethernet, TCP tunnels, and I2P can all be stitched together into a single encrypted mesh. As its documentation puts it: “Reticulum is not one network. It is a tool for building thousands of networks.”

On paper, it is one of the most ambitious pieces of independent networking infrastructure built in the last decade. In practice, by late 2026, Reticulum has become a case study in a much older, much messier problem: you can engineer a protocol to survive the loss of every central server, and still leave it entirely dependent on one person.

## The Architecture of Independence

Most “off-grid” radio projects—most famously Meshtastic and, more recently, MeshCore—are designed as products. You buy a cheap LoRa board, flash the firmware, pair it to your phone, pick your region, and start texting.

Reticulum is not a product; it is a networking stack—closer to a language than an app. Running in user space (no special kernel privileges required), the reference implementation (RNS, written in Python) builds end-to-end encrypted, multi-hop routing using established primitives: X25519 key exchange, Ed25519 signatures, HKDF, SHA-256/512, AES-256, and HMAC-SHA256 (with a pure-Python fallback for portability). Setting up an encrypted, verified link is documented as taking just three packets (297 bytes total), with keepalive overhead around 0.44 bits per second.

On top of that stack sits a surprisingly broad ecosystem of tools:

- **LXMF:** Encrypted, store-and-forward messaging designed for intermittent, ultra-low-bandwidth links.
- **LXST:** Real-time voice, push-to-talk, and telephony (constrained by radio bandwidth).
- **Nomad Network & Retipedia:** Decentralized, text-based browsing and offline knowledge hosting (including full Wikipedia .zim archives).
- **rngit:** Distributed Git hosting and collaboration directly over Reticulum, complete with signed .rsm release manifests.
- **Remote administration:** Utilities like rnsh (remote shell), rnx (remote execution), and rncp (file transfer) built to operate over slow, unreliable links.

In 2016, creator Mark Qvist dedicated the protocol itself to the public domain. For roughly a decade, he built almost all of it alone—unpaid by any corporate sponsor or foundation—alongside the Zen of Reticulum, which rejects “landlord” infrastructure and privileged network positions. Yet Reticulum’s manual explicitly refuses a formal RFC or specification, treating the code and manual as authoritative.

## The Four Fractures (With Numbers & Fact-Checks)

### 1. The License Split

In April 2025, Qvist added two restrictions to the reference license: no use in systems designed to purposefully harm humans, and no use in AI/ML training datasets.

The packaging fallout was immediate: Debian flagged the package as non-free, F-Droid eligibility was lost, GPL incompatibility was raised, and Alpine only carried py3-rns in testing. Qvist treats the exclusion as a feature (arguing Debian’s non-free avoids stale packages and Termux users can pip install rns). Structurally, critics see a contradiction: a public-domain protocol paired with a legally restricted reference implementation functions like a single-vendor bottleneck one layer down.

### 2. The “Carrier Switch,” Ports, and Repo Forensics

In December 2025—after a summer break and RNS 1.0.0—Qvist executed the “Carrier Switch,” hiding the GitHub issue tracker, turning GitHub into a read-only mirror, and shifting public development posture to rngit.

Alternative implementations multiplied (10+ named projects across Python, Rust, C++, Go, Zig, Java, and JS, including Reticulum-Go with WASM support, microReticulum, Leviculum, LXMF-rs, Beechat, rsReticulum, and prns). Not all of them are drifting away from upstream:

- **rsReticulum / Ratspeak:** Its v1.6.0 (December 15, 2026) explicitly aligned with Python RNS 1.6.2, auto-connecting to 1.6.1+/1.6.0+ backbones and matching CLI outputs, flags, and exit codes.
- **prns (the flashpoint):** In September 2026’s *Brandolini’s Reference* (18,000 words) and *A gentle look at Prns*, Qvist pointed to repo-level anomalies: 3,374 commits over ~110 days, 96.4% from one account, ~636,000 lines of Rust (~5,800 lines/day average), 506 commits referencing RNS/Reticulum behavior, a commit hook blocking AI-attribution trailers, missing RNS/LXMF copyright lines in its license file, no link to the reference on its site, and an “89×” benchmark baseline that collapsed toward ~2.4–8.4× once policies were equalized. Counterarguments invoke code readability, license hypocrisy, and Qvist’s copyright-litigation framing—while independent verification of prns against RNS 1.6.x remains unestablished.

### 3. Governance vs. Independence

On November 20, 2026, CriticalInfraLab (affiliated with Utrecht/Amsterdam researchers) circulated an invitation for a “Reticulum Developer Summit 2026/27” with no core developer slated to speak. Critics counted 6 of 9 topics (67%) as governance-oriented (including a potential foundation and fund distribution). Organizers (flok/lava) called the list a proposal and denied a governance option was removed from the survey; critics said they saw it and watched it vanish.

On funding, the record requires tight caveats: CriticalInfraLab is associated with Ford Foundation (~US$350,000) and Internet Society Foundation (~US$250,000) grants (plus OTF/AI Collaborative references), which come from researcher CVs rather than proof of funds earmarked for Reticulum—and earlier claims of NWO funding were not substantiated by the lab’s own published disclosures. On November 21, Qvist summed up his stance: “I’ll go see if I can find a rock to stare at.”

### 4. Commerce, Tactical Radios, and Tokens

Beechat builds a commercial, MIT-licensed Rust stack for Kaonic tactical hardware (with NATO DIANA 2026 cohort selection and Savox evaluation ties noted in the research, though Qvist has dismissed its working status). Ratspeak tied priority access to $RATSPEAK on Base—drawing fire from rns.moscow as a speculative “landlord” tier—yet its defidude also disclosed the BZ2 decompression-bomb flaw patched in RNS 1.1.9 (April 2026), and the project corrected licensing derivatives quickly after contact.

## Test Vectors, Downloads, and GitHub Activity: What’s Actually Measurable

One reason Reticulum arguments loop is that telemetry is patchy:

- **Test vectors & specs:** A FOSDEM 2026 BOF (Jo Kroese) tabled a draft specification and conformance/test-vector plan, yet eleven months later there is still no widely adopted, canonical conformance suite. Community efforts like thatSFguy/reticulum-specifications and runtime verifiers document wire-level constants and 1.6.x drift—proving how hard it is to keep specs synchronized with code—without substituting for an official upstream test suite.
- **Downloads & stars:** The public repo sits around ~7.9k GitHub stars (visibility, not active nodes), PyPI rns 1.6.2 (Dec 2, 2026) ships as a 612.8 kB source archive and 696.2 kB wheel (~1.3 MB), and a historical third-party Socket snapshot for 1.5.7 cited ~12,000 weekly downloads. Current verified PyPI totals, CI-filtered uniques, and an independent active-node census remain unestablished (especially after decommissioning the centralized developer testnet).
- **GitHub & repo activity:** Activity is split across a read-only/mirrored GitHub reference, private/upstream rngit development, fast-moving Rust orgs (ratspeak, Leviculum, LXMF-rs), and solo client repos. Raw commit counts alone are a terrible proxy for health—especially when AI-assisted bursts and mirror syncs distort graphs.

## Inside the Forums: A Short History of Tone and Content

The main hub, rns.recipes, shows a remarkably active, deeply technical—and routinely combative—micro-community. Across its boards (General, Help, Showcase, Build Guides, Regional, Off-topic), threads run from practical RF/protocol engineering (*Udp Backbone Interface*, *path resolving over rnode broken in 1.6.2?*, *LXMF deleting a good lora radio route*, *stamp generation timeout*, *The dummies guide*) to long-horizon architecture debates (*Post-quantum encryption on RNS*, *NomadNet Web UI*, *Columba v2.4*).

Over time, three patterns stand out in how threads age:

- **High signal, high friction:** Qvist’s *This Is Not a Teahouse* ethos sets an intentionally steep social barrier; moderators (Zenith, aetherlab) and regulars frequently match bluntness with sarcasm or hostility, locking governance threads when tempers spike.
- **Identity paradox:** Demanding a known handle or ident hash for credibility clashes with a stack whose selling point is cryptographic unlinkability.
- **Operational fallout after 1.6.2:** Alongside the November spam surge (where Qvist’s single-interface demo showed 50.44 MB filtered vs. 787 KB useful—a 64:1 ratio, not a network-wide census), users reported real migration pain from mandatory stamps, including silent LXMF failures across version splits and Columba path-fetching issues.

## Why Meshtastic and MeshCore Won the Room—and the Three Futures

Meshtastic and MeshCore (the latter cited at ~34,173 active 30-day nodes in October 2026—~91% repeaters—and 100k+ reported app users) didn’t beat Reticulum on cryptography; they won on logistics (retail boards, presets, app-store apps, self-organizing local clubs). Reticulum already has pieces of a smoother ramp—flasher.rns.moscow, MeshChatX, flashable hardware—waiting to be assembled without touching the wire protocol.

Left unresolved, the social layer points toward Gradual Drift (most likely), Institutional Capture, or Reference Freeze. The falsifiers are still straightforward: publish FOSDEM’s test vectors, track 12-month fork survivorship, fund a triager and independent audit separately from protocol veto power, and document succession. The code can survive almost anything; the open question is whether coordination can.

---

*This essay is an analysis of the Reticulum ecosystem and its community. Figures, allegations, and interpretations are presented as reported in the underlying research; contested claims and unverified measurements are identified as such.*
