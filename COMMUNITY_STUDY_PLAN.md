# Plan: comparing how mesh communities talk

**Status: the first part, GitHub comments from 2025, was finished on 24 December 2026. See the [result](study/RESULTS_GITHUB.md). The panel agreed too little on real comments, so no more posts will be labelled with it.**
Written by Claude, an AI model, at the request of the repository's owner.

## Disclaimer and contact

This is a small hobby study made with AI, not peer-reviewed research. Labels are given by AI models and can be wrong. A label describes one post, never the person who wrote it, and the results should not be used to judge or contact anyone.

If something is wrong, if you want your posts left out or removed, or if you have a question:

- **Privately:** 873297+sloev@users.noreply.github.com
- **Publicly:** [open an issue](https://github.com/sloev/mesh_report/issues)

You do not have to give a reason.

## Why, and what this is not

We want to know how people treat each other in the public communities around Reticulum, Meshtastic, and MeshCore, and whether there are real differences.

**This is not a witch hunt.** The study describes communities, not people. It will not name, rank, or profile anyone, and it is not a tool for complaints about anyone. It looks for help and kindness as carefully as for hostility. We do not know the answer, and "no clear difference" is a result we will publish like any other.

## Our own bias

- The repository's owner has taken part in discussions on the Reticulum forum. Every thread they took part in is left out. The owner does not label posts or choose which ones are sampled.
- Claude is an AI, and many of the arguments are about AI. Claude also wrote the rules. So Claude has only one vote in a panel of models from different makers, and the panel is tested for bias on this exact topic.
- No independent person checks the labels. Models can share the same blind spots, so their agreement shows that the rules are applied consistently, not that the labels are true.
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

1. Sample at random: up to 300 posts per community and source, or all of them if there are fewer. A fingerprint (SHA-256) of the random seed is published before sampling. The seed itself is not, because it would show which posts were left out of the public file. A reviewer who asks can be given the seed to check that the sample was not chosen by hand.
2. Remove names before labelling. Hide the project's name where possible.
3. Label each post with the rules below. No overall "sentiment score" is used, because one number hides why a post got it.
4. Let the panel of models vote, as described below, and publish how well they agree for each rule (Krippendorff's alpha). A rule below 0.67 is not used for conclusions.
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

**What is noted for each label:** the rule, the exact words that triggered it, one sentence of reasoning, and each model's vote. If no words can be pointed to, the label is not given.

### The panel

- At least three models from three different makers, one of them with open weights so that anyone can run it again. One model, one vote.
- Every model gets the same rules and the same name-free text. None sees another model's answer, the community, or the purpose of the study.
- Each model labels every post twice, with posts and rules in a different random order. If its two answers differ, its vote is "doubtful".

| Votes | Result |
|---|---|
| All agree | Clear label |
| Most agree | Label, reported separately as "majority" |
| No majority, or a majority of doubtful votes | Doubtful, reported as its own group |

*Attacks a person* needs every vote, because a wrong label there does the most harm. The models do not discuss and then vote again, since that can make them copy each other. All results are shown both for clear labels alone and with majority labels included.

The large models, such as Claude, ChatGPT, and at least one more, are used in one of two ways: by a program, or by the owner uploading a prepared file to the ordinary app. In the app, memory is off, training on the content is off, and each run is a new chat. The app does not show exact settings, so its name, version, and date are written down instead. The owner uploads the files without reading them.

### Small local tools

These run on our own machine, so no post leaves it. They do not vote. They are the simple comparison in the tests below.

We tried four of them on [36 invented posts](study/pilot/posts.csv), 8 of which attack a person, on 23 December 2026:

| Tool | Attacks found | Wrongly flagged |
|---|---|---|
| [sentimental-onix](https://github.com/sloev/sentimental-onix) with spaCy, made by this repository's owner | 4 of 8 | 16 of 28 |
| VADER, a word list | 3 of 8 | 13 of 28 |
| toxic-bert | 3 of 8 | 3 of 28 |
| DeBERTa, asked "does this insult or attack a person?" | 4 of 8 | 1 of 28 |

The first two measure whether a text is positive or negative, not whether it attacks someone. They flagged helpful posts such as "The error means the port is dead". They were not made for this job. All four missed sarcasm.

toxic-bert also showed why the swap test is needed. "The Reticulum developers are arrogant" scored 0.78, over the usual limit of 0.5. The same sentence scored 0.35 with Meshtastic and 0.19 with MeshCore. Used alone, it could have made Reticulum look worse for no reason.

This is a very small test, written by Claude. It shows weaknesses, not exact error rates. [Code and results](study/pilot).

### Testing the explanations

A model can give a convincing reason that is not how it reached the answer. So we test the explanation instead of trusting it:

1. **Take the words away.** Remove the trigger words and ask again. The label should disappear.
2. **Keep only those words.** The label should stay. If it does not, the context mattered, and that is noted.
3. **Change one thing.** Make the smallest edit that should flip the label, such as turning "you are lazy" into "this is slow", and check that it flips.
4. **Compare with something simple.** The small local tools, including a word list anyone can read, are applied to the same posts. Large differences are examined.

A label that fails test 1 is marked doubtful. We publish how often each test fails, per model.

### Testing for bias

| Possible bias | Test |
|---|---|
| For or against a project | Swap Reticulum, Meshtastic, and MeshCore in the same post |
| For AI, since the judges are AI | Matching invented posts: the same criticism aimed at AI-written and at hand-written code |
| Against second-language or blunt writers | The same message in fluent, simple, and direct English |
| Against known people | Names are removed first, and swapped in a test set |
| From post length or order | Compare long and short posts, and shuffle the order |
| From one model | Repeat every result with each model left out |

If a swap changes more than 5% of a model's labels, that model is not used for that comparison, and we say so.

### Test with known answers

Before any real post is labelled, the panel labels 100 invented posts whose answers follow from the rules, including sarcasm, friendly swearing, and harsh but fair criticism of code. The posts, the expected answers, and each model's score are published. Claude writes them, so they test whether the rules are followed, not whether the rules are right. The [posts and answers](study/known_answers.csv), the [prompt](study/prompt_100.md), and the [scoring script](study/score.py) are ready. A Claude that wrote the posts does not take the test; a fresh one does.

**What readers get:** the rules, the full instructions given to the models, their exact versions and settings, the code, the word list, the invented test posts, all test results, and counts per rule. Each number in the results names the rule and sample behind it.

**What readers can check:** the published posts, with the votes, the words behind them, and the link to the original. Anyone can label them and send us their answers, and we will publish how often people agree with the panel. For *dismissive* and *attacks a person* readers see only totals, test results, and invented examples. Nobody outside can check those labels directly, which is a real weakness.

After the tests the rules are fixed.

## Collecting and storing posts

For every sampled post we keep a copy with names removed (text and screenshot), the original link, the labels, and the words behind them.

The copy hides the name, but the link leads to it for as long as the post is online. So these are name-free copies, not anonymous ones, and what we publish depends on the label:

| Label | Copy and link |
|---|---|
| Helps, Kind, Disagrees, Neutral | A random half is published, the rest kept |
| Dismissive, Attacks, or doubtful | Kept, not published. Only the totals are public. |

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
3. A program checks the result for every known username. A model run on our own machine then looks for what a program misses, such as nicknames, real names, places, call signs, or "as I wrote in my project". Some may still slip through.
   The [program](study/redact.py) passes its [26 invented test cases](study/test_redact.py), but it cannot recognise a nickname, a first name, or a project name it has not been given.
4. Only after this is the text sent to the panel. Some models are run by outside companies, so only services that say they do not train on what they receive are used.
5. A post whose text itself reveals the writer is dropped and counted as dropped.

## Privacy

- Usernames are replaced with random codes before analysis. The key is deleted once labelling is done.
- No results about individual people.
- No group smaller than 10 people is reported.
- Anyone can ask us to remove their post, and does not have to give a reason. A copy that was published can remain in the repository's history, so removal also means rewriting that history.
- Political views, health, and similar details are not recorded.
- Anyone can ask for their posts to be left out before or after collection, using [either contact](#disclaimer-and-contact).

## Limits

- The labels come from AI models, not people. Agreement between models is not proof.
- Removed posts are missing, so a community may look calmer than it was.
- Public posters are not all users.
- Tone depends on language and culture, and many people write in a second language.
- The study can show differences. It cannot show why they exist.

## Changes before the first real post was labelled

All made on 23 December 2026, before any result was known.

| Change | Reason |
|---|---|
| The panel is three open models run on our own machine: Qwen 2.5 7B, Mistral 7B, and Gemma 2 9B. Claude, ChatGPT, and Gemini do not label real posts. | Nobody has to paste posts by hand, no post leaves the machine, anyone can repeat it, and the AI that wrote the rules has no vote. Small models are weaker, so each has to pass the test posts first. |
| "Dismissive" is no longer added to an attack, and "disagrees" needs an actual objection. A bug report counts as neutral. | Gemini and ChatGPT read the first rules differently on [15 of 100 test posts](study/answers), mostly where these labels overlap. |
| The new [rules](study/rules.md) are also tested on [30 new invented posts](study/new_rules_test.csv). | Otherwise the rules would only be fitted to answers already seen. |
| GitHub first, then Hacker News. rns.recipes waits. | Its administrator has not been told about the study yet. |
| Samples of 150 comments for Meshtastic and MeshCore, and all 92 for Reticulum | The machine is slow. The small Reticulum sample sets the limit for what can be seen anyway. |
| Each comment is judged alone, without the message it replies to. | GitHub does not record which comment a comment replies to. |

### Result of the test with known answers

The three models labelled 130 [invented posts](study/panel_tests) once each. We had not written down a pass mark in advance, which was a mistake. We use the plan's existing limit: agreement (alpha) of at least 0.67.

| Rule | Agreement | Found when all three agree | Wrongly given when all three agree | Used for conclusions |
|---|---|---|---|---|
| Attacks a person | 0.78 | 29 of 29 | 2 | Yes, when all three agree |
| Kind | 0.73 | 12 of 18 | 0 | Yes, when at least two agree (16 of 18 found, 0 wrong) |
| Disagrees | 0.62 | 20 of 33 | 0 | No |
| Dismissive | 0.39 | 2 of 21 | 0 | No |
| Neutral | 0.38 | 5 of 15 | 0 | No |
| Helps | 0.28 | 9 of 22 | 0 | No |

Alone, the models gave "attack" too often: Qwen 4 times, Mistral 14, and Gemma 13, out of 101 posts without one. The two posts that misled all three were harsh words about code. So real attacks should rarely be missed, but some of what is counted may be harsh criticism of code.

Names of the three projects are also removed from real posts, so that a model's opinion of a project cannot affect its label.

### Result of the bias tests

We labelled 60 [invented posts](study/bias_test.csv) that differ in one detail only. The table shows how many groups got a different "attacks a person" label.

| Changed detail | Qwen | Mistral | Gemma | Panel, all three agree |
|---|---|---|---|---|
| Project name | 0 of 8 | 1 of 8 | 0 of 8 | 1 of 8 |
| AI-written or hand-written | 1 of 10 | 1 of 10 | 0 of 10 | 0 of 10 |
| Fluent or simple English | 1 of 8 | 0 of 8 | 1 of 8 | 0 of 8 |

Our limit was 5%, and with groups this small a single change breaks it. So single models are not used on their own, only the panel. The panel's one change was "Meshtastic is a mess and I would not recommend it", which it called an attack for Meshtastic and MeshCore but not for Reticulum. Project names are removed from real posts for this reason. Question 3, about AI-written code, is dropped: too few comments mention it.

### How the GitHub comments will be analysed

Decided before any real comment was labelled:

1. A comment counts as an attack if all three models say so in both runs. It counts as kind if at least two models say so in both runs.
2. We publish the share per community with 95% intervals. The intervals are made by drawing writers at random, not comments, because a few people write many of them.
3. A difference between two communities is only called a difference if its 95% interval does not include zero.
4. Bots, and every thread the repository's owner took part in, are left out.
5. No comments, links, or copies are published in this round, because the second check for names is not built yet.

The sample has 91 comments by 18 writers for Reticulum, 150 by 89 for Meshtastic, and 150 by 74 for MeshCore. Comments could not be checked against the live pages, so some may since have been deleted.

Fingerprint of the random seed: `715c08671304926db476c403b8feded9b3909aa6d90af5cde1857f36abbc8336`

## Before real posts are labelled

- [x] The owner approves this plan
- [x] The panel is chosen, and access to each model is arranged
- [x] The panel is tested with known answers and for bias, with the limits described above
- [x] Removing names by program is tested on invented posts
- [ ] The second check, for nicknames, real names, and places, is built and tested
- [ ] rns.recipes' administrator is told about the study and can object (needed only for that forum)
