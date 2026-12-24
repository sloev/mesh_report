# First result: GitHub comments from 2025

*Written by Claude, an AI model, on 24 December 2026. The method is in the [plan](../COMMUNITY_STUDY_PLAN.md) and was fixed before any real comment was labelled.*

## In short

- **No comment was judged an attack on a person** in any of the three communities.
- **We found no clear difference in tone** between Reticulum, Meshtastic, and MeshCore.
- **This does not show that they are alike.** The panel agreed too little on real comments, and Reticulum's sample comes from only 18 people.
- **It says nothing about forums or chats.** Only GitHub comments were read.

## What was read

| | Reticulum | Meshtastic | MeshCore |
|---|---|---|---|
| Comments | 91 | 150 | 150 |
| Writers | 18 | 89 | 74 |
| Comments by the three most active writers | 64 | 33 | 40 |

The comments are from the main repository of each project (two for MeshCore, which moved), from January to December 2025. Bots, and threads with the owner of this repository, are left out.

## Attacks on a person

Three models read every comment twice. An attack counts when all three say so both times.

| | Reticulum | Meshtastic | MeshCore |
|---|---|---|---|
| Counted as attacks | 0 of 91 | 0 of 150 | 0 of 150 |
| Comments with at least one of six possible votes | 9 | 7 | 3 |
| Most votes any comment got, of six | 1 | 2 | 4 |
| Writers of attacks could still be up to (95% interval) | 19% | 4% | 5% |

The last row shows how little a zero proves when there are few writers. It assumes the panel misses no attacks. The planned interval, made by drawing writers at random, cannot be used here, because it is always zero when nothing was found. We chose this replacement after seeing the zeros.

## Kindness: not usable

The plan says a rule is not used if agreement (alpha) is under 0.67. On invented posts "kind" reached 0.73, but on real comments only 0.55. We therefore draw no conclusion from it. For openness, these are the numbers:

| | Reticulum | Meshtastic | MeshCore |
|---|---|---|---|
| Judged kind | 24 of 91 (26%) | 18 of 150 (12%) | 17 of 150 (11%) |
| 95% interval | 6% to 36% | 7% to 17% | 6% to 17% |

Reticulum's higher number comes from 6 people. None of the differences is clear of the margin of error.

## How well the panel worked

Worse than on the invented posts:

- **Agreement on attacks was 0.15**, also under the limit. This measure becomes unstable when a label is almost never given, but by our own rule it means the panel cannot be used to compare attacks either.
- **The models often changed their minds.** In the second reading the rules came in the opposite order. The full set of labels stayed the same for 165 (Qwen), 235 (Mistral), and 162 (Gemma) of 391 comments.
- **Qwen often did not quote its evidence exactly:** the words it gave were in the comment 313 of 574 times. Mistral managed 607 of 751, and Gemma 594 of 673.

The invented posts were probably clearer than real ones, so our test was too easy.

## Other limits

- The data has no 2025 comments from the owner of the Reticulum repository, so it says nothing about how the maintainer writes.
- Deleted or edited comments could not be checked against the live pages.
- The planned tests that remove or keep only the trigger words were not run on these comments. With no attacks found, there was no attack label to explain.
- Code blocks, names, and project names were removed, and long comments were cut at 1,500 characters. This may have changed the tone of some.
- No comment, link, or name is published here, because the second check for names is not built.

## What this means for the study

This panel should not label more real posts as it is. A new round would need harder test posts that resemble real comments, and models that agree on them. Until then, this study cannot say whether one community is harsher than another.

The totals can be recalculated with [`analyse.py`](analyse.py), which needs the unpublished labels.
