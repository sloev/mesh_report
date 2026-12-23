# Plan: comparing how mesh communities talk

**Status: draft, 23 December 2026. No posts have been collected for this study.**
Written by Claude, an AI model, at the request of the repository's owner.

## Why, and what this is not

We want to know how people treat each other in the public communities around Reticulum, Meshtastic, and MeshCore, and whether there are real differences.

**This is not a witch hunt.** The study describes communities, not people. It will not name, rank, or profile anyone, and it is not a tool for complaints about anyone. It looks for help and kindness as carefully as for hostility. We do not know the answer, and "no clear difference" is a result we will publish like any other.

## Our own bias

- The repository's owner has taken part in discussions on the Reticulum forum. Every thread they took part in is left out. The owner does not label posts or choose which ones are sampled.
- Claude is an AI, and many of the arguments are about AI. A person who is neither the owner nor Claude must label at least 200 of the sampled posts without seeing Claude's labels.
- Claude has already read some heated Reticulum threads for the main report, chosen because they were busy or disputed. They are not representative, and are used only if the random sample picks them.
- These rules are published before collection. Later changes are listed with a reason.

## Questions

1. How often do replies help, disagree about ideas, or attack a person?
2. How are first-time posters answered?
3. Is the tone different when the topic is AI-written code?
4. Who can moderate, are the rules public, and how often are threads locked?

## Sources

| Source | Use |
|---|---|
| GitHub issue comments, from the public [GH Archive](https://www.gharchive.org/) | Main comparison, same period for all three |
| Hacker News comments | Second comparison, after removing unrelated uses of "reticulum" |
| rns.recipes | Described on its own. A forum and a bug tracker are not alike, so it is not ranked against GitHub |
| Published rules and moderator lists | Question 4 |

Reticulum closed its GitHub issues in late December 2025, so GitHub is compared for 1 January to 27 December 2025. A first count for that period found 92 issue comments with text for Reticulum, 4,752 for Meshtastic firmware, and at least 951 for MeshCore, which changed address that year. Ninety-two is few, so only large differences could be detected.

**Not used**

- Matrix, Discord, and other chat rooms, including copies of deleted ones. People there did not expect to be studied.
- Anything its author had deleted, or asked to have deleted, before we collected it, when we know of it. A copy existing somewhere is not permission.
- Any source that blocks automated reading, unless it gives permission. Today that includes Reddit.

An archive can hold comments that were later deleted. Each sampled comment is checked against the live page where that is possible, and dropped if it is gone. Where it is not possible, we say so.

## Method

1. Sample at random: up to 300 posts per community and source, or all of them if there are fewer. A fingerprint (SHA-256) of the random seed is published before sampling, and the independent person gets the seed to check that the sample was not chosen by hand. The seed itself is not published, because it would show which posts were left out of the public file.
2. Remove names before labelling. Hide the project's name where possible.
3. Label each post with the rules below. No overall "sentiment score" is used, because one number hides why a post got it.
4. Compare Claude's labels with the human's, and publish the agreement (Cohen's kappa). A label below 0.6 is not used for conclusions.
5. Publish shares with 95% intervals, and how many different people wrote the posts, so a few busy writers are not mistaken for a community.

## Explaining every label

Each label answers one yes-or-no question:

| Rule | Question | Counts (invented example) | Does not count (invented example) |
|---|---|---|---|
| H1 Helps | Does it give information or a step the other person can use? | "Try a lower bandwidth, then restart." | "Read the manual." |
| K1 Kind | Does it thank, welcome, or encourage someone? | "Nice work, thanks for sharing." | "Thanks for nothing." |
| D1 Disagrees | Does it object to an idea, code, or a decision? | "This design will break on slow links." | "You always break things." |
| S1 Dismissive | Does it brush someone off or mock what they made, without a reason? | "Another toy nobody needs." | "I don't need this, because I use a cable." |
| A1 Attacks | Does it insult a person or claim bad things about their character? | "You are too lazy to learn." | "This code is lazy." |
| N0 Neutral | None of the above | "Version 2 is out." | |

A post can have several labels. Quoted text from other people is not counted.

**What is noted for each label:** the rule, the exact words that triggered it, one sentence of reasoning, and whether it was clear or doubtful. If no words can be pointed to, the label is not given. Doubtful posts are reported as their own group, not forced into a label.

**Checks on the AI**

- An AI's stated reason may not be how it really reached the answer. So the human checks whether the *words and the rule* support the label, not whether the reason sounds convincing.
- Each post is labelled twice, separately. Labels that change between runs are marked doubtful.
- Names of projects and people are swapped in a test set. If a label changes because the name changed, that is bias, and we publish how often it happens.
- A simple word list, which anyone can read and rerun, is applied to the same posts. Large differences from the AI's labels are examined and explained.
- Every result is also calculated from the human's labels alone.

**What readers get:** the rules, the full instructions given to the AI, its exact version and settings, the code, the word list, a table counting where the AI and the human disagreed, and counts per rule. Each number in the results names the rule and sample behind it.

**What readers can check:** the published posts, with the label, the words behind it, and the link to the original. For *dismissive* and *attacks a person* they see the totals, invented examples, and the independent person's statement.

The rules are first tried on 50 posts that are not used in the results. After that they are fixed.

## Collecting and storing posts

For every sampled post we keep a copy with names removed (text and screenshot), the original link, the labels, and the words behind them.

The copy hides the name, but the link leads to it for as long as the post is online. So these are name-free copies, not anonymous ones, and what we publish depends on the label:

| Label | Copy and link |
|---|---|
| Helps, Kind, Disagrees, Neutral | A random half is published, the rest kept |
| Dismissive, Attacks, or doubtful | Kept, not published. Only the totals are public. The independent person checks these posts and states publicly whether the labels hold up. |

Otherwise the study would publish a list of links to people it says behaved badly. A post with labels from both rows is treated as the second row. Because half of the other posts are also left out at random, a missing post says nothing about its label. The published file explains this.

If an author deletes a post, its link stops working and no longer leads to a name. Our copy stays, unless they ask us to remove it.

The owner does not open the unpublished posts.

**Collecting**

1. Use the site's own export or API first, and read web pages only if there is none. Follow `robots.txt` and the site's terms, and never log in or get around a block.
2. Make one request at a time, a few seconds apart, and stop if the site slows down or asks us to.
3. First list only thread addresses, dates, and reply numbers. Draw the random sample from that list, then fetch only the sampled posts and the message each one replies to.
4. Remove excluded threads before sampling.

**Removing names before labelling**

1. Names are replaced in the page before the screenshot is taken. Drawing a box on a finished picture can leave the name recoverable.
2. Also removed: avatars, identity hashes, exact times, email addresses, links, @mentions, signatures, and quoted text.
3. A program checks the result for every known username. The independent person then looks for what a program misses, such as nicknames, real names, places, call signs, or "as I wrote in my project".
4. A post whose text itself reveals the writer is dropped and counted as dropped.

## Privacy

- Usernames are replaced with random codes before analysis. The key is deleted once labelling is done.
- No results about individual people.
- No group smaller than 10 people is reported.
- Anyone can ask us to remove their post, and does not have to give a reason. A copy that was published can remain in the repository's history, so removal also means rewriting that history.
- Political views, health, and similar details are not recorded.
- Before collection, the owner checks what data protection law (GDPR) requires.
- Anyone can ask for their posts to be left out through [an issue](https://github.com/sloev/mesh_report/issues) or a private channel, to be named before collection starts.

## Limits

- Removed posts are missing, so a community may look calmer than it was.
- Public posters are not all users.
- Tone depends on language and culture, and many people write in a second language.
- The study can show differences. It cannot show why they exist.

## Before anything is collected

- [x] The owner approves this plan
- [ ] An independent person agrees to label posts
- [ ] The GDPR check is done, including publishing copies with links and the independent person's access
- [ ] Removing names is tested on invented posts
- [ ] A private contact for opt-outs is named
- [ ] rns.recipes' administrator is told about the study and can object
