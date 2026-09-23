# Known issues and things to fix later

## Do not redo these

**Read this table before proposing anything.** One row per question that is closed. The linked section has the
numbers; the row is there so nobody spends a night rediscovering a verdict. A row moves out of this table only
by the route its own section names.

| Question | Verdict | Where |
|---|---|---|
| Widen the search past 8/16 (16/8 and beyond) | **Won't do.** The moves it changes stay inside the two-ply band | [link](#wont-do-widen-the-search-further-168-and-beyond-2026-09-16) |
| Fold near-identical lookahead boards (`LOOKAHEAD_FOLD_PX` 1.0) | **Adopted.** Null at n=50 (CI -7% to +8%) for 0.42x the time; above 1 px untested | [link](#measured-where-the-frames-of-a-drop-go-and-how-alike-the-lookahead-boards-are-2026-09-23) |
| Widen `HELD_TOP` to 24 after folding (same cost as before folding) | **Won't do, user's call (2026-09-24).** 96% of the moves it changes leave the two-ply band by a median of 12 points, but only 5.1% change: about +3-4% for a night of n=300 | [link](#wont-do-widen-the-search-further-168-and-beyond-2026-09-16) |
| Expand a third ply | **Null** at n=50. 86% of its changed moves swap inside the band | [link](#measured-and-dropped-third-ply-expectation-2026-09-11) |
| Deepen the lethal filter to two plies | **Won't do.** No dangerous position splits on it | [link](#wont-do-deepen-the-lethal-filter-to-two-plies-2026-08-20) |
| Reorder candidates inside the tie band | **No effect** (n=133). The band is indifferent | [link](#settled-the-tie-band-really-is-indifferent-2026-08-19) |
| Order the band with a board score, learned or hand-written | **Closed.** 70.9% of banded positions hold a single board, and the merge outcome differs in 0.0% | [link](#measured-the-two-ply-band-mostly-holds-a-single-board-2026-09-13) |
| REINFORCE on the linear candidate ranker | **Closed.** With a baseline per move the gradient direction is consistent across 1024 episodes, but steps of 1-4% along it change neither greedy nor sampled score, and the first run's larger steps cost 5% | [link](#measured-and-closed-reinforce-on-the-linear-ranker-2026-09-17) |
| Put a learned board score at the leaves of the two-ply search | **Closed.** The BC ranker escapes the two-ply band 0.9% at lambda 1 and 7.8% at lambda 10, below the V that was already null | [link](#measured-adding-v-to-choose_x-does-not-move-score-n150-2026-09-12) |
| Add a learned V to `choose_x` | **Null** at n=150 | [link](#measured-adding-v-to-choose_x-does-not-move-score-n150-2026-09-12) |
| Predict how a game ends | **Cannot.** The cheap screens are exhausted | [link](#settled-how-a-game-ends-cannot-be-predicted-the-cheap-screens-are-exhausted-2026-08-30) |
| Tune an existing penalty weight (raise or cut a multiplier) | **Closed.** No nonzero multiplier escapes the band more than ~12%, and the four highest were A/B'd at n=50 with nothing significant and three leaning negative | [link](#remeasured-through-the-two-ply-decision-2026-09-14) |
| Retire a term to simplify: `size_order_pair` / `excess_same` / `valley_grow` / `center` / `size_order_ideal` (2026-08-21), `foreign_aim` / `merge_big_side` / `bury` (2026-09-20) | **Keep, all eight.** Every cut is null on score; the five old ones and `merge_big_side` / `bury` lean negative, and `foreign_aim` is dead flat on score while the early pile stands 6.5% taller without it (t=-6.96). On the folded policy (2026-09-23) `pit` (+2.6%) and `bury_lone` (-0.9%) are null and kept, `corner_pocket` is below an A/B (0.4% band escape), and **`perch` is +3.3% exact (t=1.93, n=200, not significant) but -5.1% under a +-10px error (t=-1.77)**, so kept. Exact-sim nulls or gains on tidiness terms are not deletions: measure the cut under the error | [five](#measured-one-night-of-ab-runs-2026-08-21), [the rest](#measured-the-foreign_aim-threshold-and-its-removal-2026-09-20) |
| Continuous corner and height terms | **Dropped.** Candidates differ by fractions of a px | [link](#measured-and-dropped-continuous-corner-and-height-terms-2026-09-05) |
| Penalize a landing walled off from the partner | **Dropped** | [link](#measured-and-dropped-landing-walled-off-from-the-partner-2026-08-30) |
| Make a bury with type gap 1 cheaper | **Dropped** | [link](#measured-and-dropped-making-a-bury-with-type-gap-1-cheaper-2026-08-23) |
| Refund size order on a drop that fills an existing next rung, gated on fullness or not | **Closed.** Ungated: null at n=100 with `early_score` / `early_crown` significantly negative. Gated at 10 fruits: the early game comes out identical to the last digit and score is still null (+0.7%, t=0.29, n=100). Required n ~4500, decided against | [link](#measured-and-dropped-refunding-size-order-on-a-drop-that-fills-an-existing-next-rung-2026-09-18) |
| Vertical size order / stage gate / trapped-fruit penalty | **Reverted** | [link](#vertical-size-order-stage-gate-trapped-fruit-penalty-2026-08-18-reverted) |
| Decide perch acceptance by "orange or bigger" | **Rejected** | [link](#deciding-perch-acceptance-by-orange-or-bigger-2026-08-20-rejected) |
| `bumpiness` / `big fruits not close enough` / `packed_small_side_penalty` / `bury_block` | **Retired**, each after its own A/B | [bump](#retired-bumpiness-height-variance-2026-08-21), [big](#retired-big-fruits-not-close-enough-2026-08-21), [packed](#retired-packed_small_side_penalty-2026-08-19), [block](#bury_block-was-retired-2026-08-18) |
| Finer candidate spacing (`CANDIDATE_STEP` 12 -> 3) | **Reverted.** 2.2x the cost, unjudgeable at the n it was run | [link](#measured-and-reverted-candidate_step-12--3) |
| Chase the 1-3px merge windows | **Stop.** Indistinguishable from overfitting to the sim, and a sim A/B cannot detect that | [link](#remaining-misses-the-1-3px-window-unresolved) |
| Tune `foreign_aim`'s threshold (`FOREIGN_AIM_CENTER_FRAC` 0.20 -> 0.10 or 0.40) | **Both null** at n=100, although the threshold escapes the two-ply band 7-16%, far more than any weight. Definitions have the leverage; this one still did not pay | [link](#measured-the-foreign_aim-threshold-and-its-removal-2026-09-20) |
| Cut `foreign_aim` | **Keep.** Score-null in the exact sim (+0.6%, 50/50), but **-7.2% (t=-3.22, n=150, every metric significant) under a +-10px aim error** on the folded policy, after -5.6% (t=-1.92) pre-folding. The exact sim undervalues tidiness terms; measure deletions under the error | [link](#measured-the-foreign_aim-threshold-and-its-removal-2026-09-20) |
| Turn `AIM_SPREAD` on, or model the aim error | **Everything stays exact-aim** by decision; the error of live play is unmeasured | [link](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15) |

**Traps in how things get measured** (these are about method, not about one rule):

| Trap | What to do instead | Where |
|---|---|---|
| Reading a rise or fall in the mean as an effect | Score noise is huge; read the paired t and CI, and divide out the required n **before** running | [link](#how-to-measure-traps-we-keep-stepping-in) |
| Screening on "what fraction of moves change" | Screen on **what fraction escapes the band** | [link](#screen-on-does-it-escape-the-band) |
| Dropping a variant because a pinned test went red | A red test restates "the move changed". Read the per-candidate breakdown of that one position | [link](#a-failing-pinned-test-is-not-a-screen-2026-09-16) |
| Choosing weights by a home-made structural metric | All 3 rules chosen that way screened well and were negative on every A/B metric | [link](#how-to-measure-traps-we-keep-stepping-in) |

## Contents

- [Current approach: fixed-point observation of seed 642746](#current-approach-fixed-point-observation-of-seed-642746-2026-08-19)
- [Investigated: why corner watermelons do not happen](#investigated-why-corner-watermelons-do-not-happen-2026-08-29) ← why the target shape does not appear
- [Open tasks](#open-tasks)
- [New term: pit](#measured-when-adding-a-new-term-pit-2026-08-23) ← most recent addition
- [How to measure](#how-to-measure-traps-we-keep-stepping-in) ← read before reporting numbers
- [Adopted: widen the lookahead to 8/16](#adopted-widen-the-lookahead-to-816-2026-09-05) ← widened the search
- [Where the frames of a drop go](#measured-where-the-frames-of-a-drop-go-and-how-alike-the-lookahead-boards-are-2026-09-23) ← 12.8% of drops never settle (endless floor roll); **adopted folding the lookahead boards at 1 px (0.42x time)**
- [Measured and dropped: third-ply expectation](#measured-and-dropped-third-ply-expectation-2026-09-11) ← a deeper search only reshuffles inside the band
- [Won't do: widen the search further](#wont-do-widen-the-search-further-168-and-beyond-2026-09-16) ← **do not propose 16/8 again**; what would reopen it is written there
- [Settled: the tie band really is indifferent](#settled-the-tie-band-really-is-indifferent-2026-08-19) ← the dead end of weight tuning
- [Refunding size order on a drop that fills a next rung](#measured-and-dropped-refunding-size-order-on-a-drop-that-fills-an-existing-next-rung-2026-09-18) ← **closed**; the definition error is real, the fullness gate removes the early cost exactly, and score still does not move
- [What decides size-order breaks](#measured-what-decides-size-order-breaks-2026-09-14) ← big filters, not ties, break the order; **adopted y-aware valleys + size order 6.0 (+6.3%)**
- [Aim error costs a fifth of the score](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15) ← the error costs 20%; `AIM_SPREAD` wins part of it back but **stays off by decision** (play is exact)
- [Candidate spacing and the merge window](#candidate-spacing-and-the-merge-window-2026-08-22) ← a case where candidate generation, not weights, was the cause
- [In progress: big draws and ladders after the floor fills](#in-progress-big-draws-and-ladders-after-the-floor-fills)
- [Investigated: how the board collapses](#investigated-how-the-board-collapses-2026-08-18)
- [A failing pinned test is not a screen](#a-failing-pinned-test-is-not-a-screen-2026-09-16) ← a red test restates "the move changed"; read why before dropping a variant
- [Rules tried and reverted or retired](#rules-tried-and-reverted-or-retired)
- [Investigated: sudden death from scattered low-tier fruits late in the game](#investigated-sudden-death-from-scattered-low-tier-fruits-late-in-the-game)
- [Material arithmetic (distance to a double watermelon)](#material-arithmetic-distance-to-a-double-watermelon)
- [When to move](#when-to-move)
- [Policy (bootstrap) design](#policy-bootstrap-design)
- [Training](#training)
- [Adding V to choose_x does not move score](#measured-adding-v-to-choose_x-does-not-move-score-n150-2026-09-12) ← the dead end of the learned value function
- [The two-ply band mostly holds a single board](#measured-the-two-ply-band-mostly-holds-a-single-board-2026-09-13) ← why board features cannot order the band
- [Ranking candidates by their own post-drop features breaks the BC ceiling](#measured-ranking-candidates-by-their-own-post-drop-features-breaks-the-bc-ceiling-2026-09-16) ← **the one line that opened**; late game 4.4x control against the old student's 1.4x
- [REINFORCE on the linear ranker](#measured-and-closed-reinforce-on-the-linear-ranker-2026-09-17) ← closed: a consistent gradient, and no step along it helps

## Current approach: fixed-point observation of seed 642746 (2026-08-19)

**Look only at the one game of seed 642746 and fix obvious blunders one at a time. The goal is a corner watermelon
(and beyond that a double watermelon).**

The reason for this approach is in
[Settled: the tie band really is indifferent](#settled-the-tie-band-really-is-indifferent-2026-08-19).
The existing weights have no leverage, and no difference an A/B can pick up remains. Defects at the level of a single
position, on the other hand, are deterministic quantities, so they are visible without going through score noise.

The tracing procedure is in
[CLAUDE.md](CLAUDE.md#do-not-run-an-ab-while-obvious-blunders-remain).
Only the symptoms found and their diagnoses are kept here.

**Name moves by `move` in the `view_sim` footer (1-based).** Changing the policy makes play
diverge before that move, so the same move number points to the same position only before the change. To check whether it was fixed,
do not play through; replay the pre-change moves up to that position and compare there.

### Measured when adding a new term: pit (2026-08-23)

**Symptom**: move 16 of seed=212721. On a clean downhill of pear, orange, apple, grape and cherry,
a strawberry is driven like a wedge into the pit between orange and apple. That one fruit is pushed left on move 21
by the peach merge and is still on the board at move 40.

**The cause is how a two-way choice is priced**. The 37 candidates land in only 5 places, and every one of them breaks some rule:

| Landing | What it is | score | bury | size_order | eval |
|---|---|---|---|---|---|
| 204.5 | wedge into the big-side pit (the chosen move) | 0 | 0 | 9.30 | −9.30 |
| 355.7 | correct small-side spot; a type-gap-1 roof over a lone cherry | 0 | 15.0 | 1.66 | −16.75 |

Making the roof side cheaper died for lack of a window (→[type gap 1 of bury](#measured-and-dropped-making-a-bury-with-type-gap-1-cheaper-2026-08-23)).
The pit side is exactly the shape the `_size_order_exempt` docstring names, yet its only price was the global
pair difference of 1.5 in `_size_order_penalty`, and that lever is dead
(→[Ideas that did not work](#ideas-that-did-not-work-dropped-at-screening)).

**What was added**: `_pit_penalty` (→[rule list](#current-penalty-rules)).
The third one, looking **sideways**, where `_bury_penalty` looks above a fruit and `_perch_penalty` below.

**Deterministic per-position quantities** (234 positions / seed 910000-5 / steps 0-120 / stride 3):

- pit is nonzero for 71.7% of candidates, and **the candidate range is > 0 in 82.9% of positions** (median 2.0 rungs)
- The nonzero rate by move range goes from 31.3% at moves 0-39 to **97.6%** at moves 78-117. Late in the game it applies to every candidate, but
  **the range stays at 2.0 rungs** (> 0 in 94.9% of positions), so it does not degenerate into a constant offset
- Band escape is 6.0% at w=4.0, **12.4% at 8.0**, 19.2% at 16.0
- Weight window: below 4.0 move 16 is not fixed. Up to 24.0 every existing test stays intact
- Conflicts with the valley-growing bonus are 0.6% of candidates (of 518 growing candidates, 52 increase pit).
  `PIT_MIN_GAP` 2 lines up exactly with "one above held" in `valley_grow_bonus`, so they do not contradict

**The A/B is null** (n=50, cap 400, baseline reused with `compare_b_only`):

| Metric | A | B | Δ | t |
|---|---|---|---|---|
| score | 2450.22 | 2482.28 | +1.3% | 0.43 |
| steps | 246.1 | 248.4 | +1.0% | 0.40 |
| merges | 224.2 | 226.6 | +1.1% | 0.39 |
| cascades | 23.28 | 24.28 | +4.3% | 1.15 |
| max_type | 9.34 | 9.36 | +0.2% | 0.21 |
| early_crown | 348.1 | 346.1 | −0.6% | −1.10 |

win/loss 26/24. The CI crosses 0 for every metric. **No claim is made that it raises score.**
The reason for adding it is fixing a per-position defect, treated the same as [perch](#measured-when-adding-a-new-term-perch-2026-08-20) and
the floor-filled check. **To the next person who touches the weight: this term has not been validated by score.**

**This is a trade, not a free improvement**. Swapping only the policy and fixing the dirt metrics to the three terms from
before pit (bury / perch / corner) (6 seeds × 220 moves, 1258-1282 positions):

| | without pit | with pit | Δ |
|---|---|---|---|
| Moves that dirtied the board | 28.4% | 29.4% | +1.0pt |
| of which avoidable | 11.2% | 12.1% | +0.9pt |
| Total dirt added / move | 6.176 | 7.695 | **+24.6%** |
| Pits left on the board / move | 3.835 | 2.426 | **−36.7%** |

**Pits fall by nearly 40%, but roofs, shoulders and corner pockets rise by just over 20%.** The term reassigns which violation
to take, so that is expected, but **the premise that "one pit is worse than one roof"
has only been checked on one game of seed 212721 (it stayed 24+ moves).**
A null A/B is consistent with this trade. If you doubt it, first measure fossil age
split by pits created versus roofs created (the classification in `scripts/fossils.py` can be reused).

**It always overlaps with perch**: the `_is_rung` condition is exactly inverted, so a fruit counted by `_perch_penalty`
is by definition also counted by `_pit_penalty`. Measured, of the 12169 fruits pit picks up,
20.3% overlap, and per candidate 34.9% are nonzero in both. 80% are shapes only pit sees, but
**when tuning weights, know that the two add up**.

### Won't do: deepen the lethal filter to two plies (2026-08-20)

The idea of discarding, before eval, surviving candidates where "wherever next is dropped, the game dies". On seed 642746
after the `GRAVITY` calibration (it dies stuck at move 209, never by choosing a lethal move while a living one exists),
**of 10 dangerous positions, 0 have candidates split by being stuck on the second move**.
At move 208, **all 50 surviving candidates are stuck on the second move**, so there is no room to choose at all.

The board drops from "50 surviving candidates" to "all 50 are dead ends" in one move, so
**the branching point is 3 or more moves earlier and in principle invisible to a two-move lookahead**.
The cost is running every x of next per candidate (over 30x the search), so it does not pay even if limited to dangerous positions.

*The physics before calibration gave the same conclusion (only 2 of 20 dangerous positions split,
and in both the chosen move was not on the stuck side).*

### Measuring fruits that never merge (fossils) (2026-08-20)

`scripts/fossils.py`. Gives each fruit an id and counts the moves until it merges away.
On seed 642746 (209 moves), **253 fruits are born, with median age 3 moves**. However,
**12 (4.7%) stay 50 moves or more**. Classified by the gap above them (in fruit-moves):

| age | touch | near | far | none | partner on board |
|---|---|---|---|---|---|
| 0-5 | 2.0% | 0.0% | 0.0% | **98.0%** | 58.2% |
| 5-20 | 13.6% | 3.9% | 1.8% | 80.7% | 58.1% |
| 20-50 | 11.9% | 20.1% | 6.6% | 61.3% | 58.8% |
| **50+** | **46.6%** | 16.9% | 2.7% | 33.8% | **66.1%** |

- **Short-lived fruits have nothing above them 98% of the time.** Having a roof clearly correlates with staying
- **Fruits that stay have a partner on the board in 66.1% of moves.** They are missed merges, not waiting merges.
  This is the supply-side hole in "merging cannot keep up with supply" (→[scattered low tiers late](#investigated-sudden-death-from-scattered-low-tier-fruits-late-in-the-game))
  **The road of turning this number directly into a penalty was measured and closed on 2026-08-30**
  (→[landing walled off from the partner](#measured-and-dropped-landing-walled-off-from-the-partner-2026-08-30))
- **The numbers are diagnostics and must not be the basis for choosing a weight**
  (→[How to measure](#how-to-measure-traps-we-keep-stepping-in))

### Measured when adding a new term: perch (2026-08-20)

**Symptom**: on a board that has grown a pineapple + pear, cherries and strawberries are placed on top of that pile.
A small fruit once placed there stays 20+ moves without meeting a partner (the same fruit sits on the pineapple at moves 97-101
and on the peach at moves 103-122).

**The cause is a hole in the rules, not a weight.** No term looked at "a small fruit on top of a big fruit":

- `_bury_penalty` counts only the `over.type > under.type` side. The inverted
  shape of "a small fruit sitting on a big one" slips through
- `_size_order_penalty` excludes vertically stacked pairs with `abs(a.x - b.x) < min(r) * 0.5`
  as the same column
- The remaining sideways pairs are removed by `_size_order_exempt` too (back then **one partner anywhere
  on the board** granted the exemption, so the cherry at move 97 was exempted by its partner at the far edge, x=384.
  Now only a partner in the same valley counts)

Splitting move 97 (board `appl@51 pine@78 oran@145 grap@209 peac@222 pear@290 oran@324 grap@372 cher@384`,
held=cherry) by candidate, only the 4 that put it on the pineapple pile have eval 0.275 with every term near 0,
and all the rest carry bury 20.0 and score −18.8 or lower. **It is not a tie band; a single term decides the order**
(→[telling them apart in the tracing procedure](CLAUDE.md#do-not-run-an-ab-while-obvious-blunders-remain)).
On a board where every placement buries something, only "putting it on top" was free.

**What was added**: `_perch_penalty` (→[rule list](#current-penalty-rules)).
The inverse of `_bury_penalty`; the check is not contact but "inside the big fruit's footprint, with its bottom
above that big fruit's center". The cherry at move 97 does not touch the pineapple; it sits in the valley between apple and orange
(gap to the pineapple top 46.3), so a contact-based check cannot pick it up.

**Weight sweep (150 positions / 5 seeds, deterministic per-position quantities)**:

| | master | w=4.0 | w=8.0 | **w=16.0 (adopted)** |
|---|---|---|---|---|
| Agreement with master | (baseline) | 86.7% | 81.3% | **80.0%** |
| Moves that created a perch | 38/150 | 30 | 25 | **21** |
| of which avoidable but remaining | 19 | 11 | 6 | **2** |

- **In 19 of the 38, every candidate creates a perch** (unavoidable), so that is the floor.
  w=16.0 fixes 17 of the 19 avoidable ones
- **From 8.0 to 16.0 agreement only drops from 81.3% to 80.0%, while fixes rise from 13 to 17.**
  Doubling the weight barely moves moves because the term acts as a binary filter
  with no sensitivity to its level (x0.5-x2.0 below)
- Cherry × pineapple becomes 64.0, above one bury (20.0) and close to foreign_aim (100.0).
  It is adopted knowing that this level **avoids perches even at the cost of rejecting a merge**
- The 20.0% change in moves is on par with fixing the bury window (21.6%)

**Does it escape the band** (254 positions, `--eps 0.1`, measured by adding `x0.0` to `band_escape.py`):

| Term | Moves change | Escapes the band |
|---|---|---|
| **perch x0.0** | **22.8%** | **22.8%** |
| foreign_aim x0.0 | 22.8% | 22.8% |
| bury x0.0 | 21.3% | 21.3% |
| size_order x0.0 | 18.1% | 16.5% |
| big_layout x0.0 | 19.3% | 3.5% |
| perch x0.5 / x1.5 / x2.0 | 4.3% / 2.4% / 3.1% | 3.9% / 2.4% / 3.1% |

**Every changed move escapes the band.** Like foreign_aim and bury it works as a binary filter of "applies or not",
and tuning the weight (x0.5-x2.0) moves only the usual 3-4%.
As [The existing weights have no leverage](#the-existing-weights-have-no-leverage) concluded, what worked
was not the weight but **the definition of what counts as a penalty**.

**A/B n=10 (seed 956314-, max_steps=400, A=no perch / B=with perch)**:

| Metric | A | B | Δ | t |
|---|---|---|---|---|
| score | 2173.10 | 2124.60 | −2.2% | −0.26 |
| steps | 223.2 | 215.5 | −3.4% | −0.49 |
| merges | 202.6 | 196.0 | −3.3% | −0.43 |
| cascades | 19.10 | 21.10 | **+10.5%** | 1.36 |
| max_type | 9.20 | 9.30 | +1.1% | 0.43 |

**It says nothing.** Not a single row is significant (the score 95% CI is [−464.8, +367.8],
paired SD=582.0, n=130 needed to speak to ±100 points), and the seed head-to-head is win 5 / loss 5.

- **The −2.2% is made by a single seed.** seed=956317 goes 3189 → 1780 (−1409);
  without it the mean is +102.7. The median difference is −3.5, essentially zero
- **Seeds reaching max_type 10 are 3 vs 3.** 956317 and 956321 drop from 10 → 9, while
  956318 and 956319 rise from 9 → 10. [When the vertical size order was reverted](#vertical-size-order-stage-gate-trapped-fruit-penalty-2026-08-18-reverted)
  the worsened seeds all went max_type 10 → 9, but that pattern does not appear here
- Only cascades is +10.5% (t=1.36), the one metric that leans plausibly

**How to read it**: n=10 only detects a large collapse, and none appeared. It is not evidence of improvement either.
The basis for keeping the rule is still the per-position quantities above and the fraction escaping the band.

## Investigated: why corner watermelons do not happen (2026-08-29)

Traces of 20 games (seed 803000-803019, bootstrap, `--max-steps 400`, every game died naturally,
4730 moves total). Per move, the gap between the biggest fruit and the wall/floor and the type occupying the bottom corner were recorded.

Stages reached: **melon 20/20, watermelon 5/20, corner watermelon 1/20** (803014).
**Every game reaches melon. Only what comes after is stuck.**

### Two melons never sit on the board at once

In 4730 moves, the number of moves with two melons on the board at once is **0**. In all 5 games that made a watermelon,
the second melon was **born inside the cascade of the same move and merged immediately**.
A position of "line up two melons and then aim" never occurred with the current policy, so
before adding rules built on that premise (making room for the second one, and so on), first check the premise.

### The dividing line is whether the watermelon is on the floor when it forms

In 4 of the 5 games that made a watermelon, the previous state was a corner melon (wall 1.9 / floor 1.9). And
**the watermelon produced is almost always knocked out of the corner** (wall 54-87 right after it forms).
Whether it becomes a corner watermelon split only on whether it **touched the floor** at that moment:

| seed | wall right after | floor right after | final floor | result |
|---|---|---|---|---|
| 803014 | 77.7 | **2.0** | 1.9 | corner watermelon |
| 803011 | 87.1 | **3.3** | 103.6 | on the floor once, lifted later |
| 803008 | 55.3 | 47.9 | 58.4 | born on top of the pile |
| 803000 | 54.2 | 60.6 | 31.6 | same |
| 803003 | 1.8 | 105.4 | 112.8 | same |

Only the 2 games born on the floor could roll back to the wall. **Pushing it toward the wall is not the problem in itself**
(the 16 games other than the 4 type-A games below have wall ≤ 12 in roughly 70% or more of the moves where the biggest fruit is tier 8 or above).

### The floor is lost on cascade moves

Of the **1751 moves** where a big fruit (tier 8 or above) was wall-anchored **and also on the floor**, the moves where it left
the floor by 10 or more on the next move are **11 (0.6%)**. These 11 moves are heavily skewed toward cascade moves:

| | n | mean merges | 2+ chain | 3+ chain | fruit dropped |
|---|---|---|---|---|---|
| moves that left the floor | 11 | 3.82 | 72.7% | 63.6% | dekopon 5 / orange 4 / grape 2 |
| all others | 1740 | 0.93 | 21.7% | 9.8% | orange 360 / cherry 355 / straw 344 |

Moves 85→86 of seed 700001 are typical. The recoil of a 3-step cascade on the small side moves a dekopon that was on the floor
31 to the right, slipping under the corner melon, and floor goes 2.0 → 35.6. For the next 182 moves,
it never returns to the floor (the watermelon made on move 166 also stays 35-47 above it).

**`_corner_pocket_penalty` watches this shape (a small fruit outside and below the big fruit) at 50 points, but
it only applies to the move about to be dropped.** The path where an existing fruit slips under through cascade recoil goes through untouched.

### Example: move 40 of 803005 (on a merge move the layout does not enter eval)

`held=grape` / `next=cherry`, 48 candidates. **Left (x 28-60) and middle (x 132-180) are
exactly the same 4-step cascade** (grape→dekopon→orange→apple, score 52),
and the only eval difference is bury:

| candidate | score | bury | pit | tiebreak | bigside | eval |
|---|---|---|---|---|---|---|
| left x=60 (the chosen move) | 52 | 0.00 | 8.0 | 0.14 | −0.50 | **44.36** |
| middle x=180 | 52 | **20.00** | 8.0 | 0.02 | −0.50 | 24.48 |

The resulting board is better in the middle:

| | biggest fruit (peach) wall / floor | size_order (raw value while exempt) |
|---|---|---|
| left x=60 | 1.9 / **31.6** (stays lifted) | 13.8 |
| middle x=180 | 2.0 / **1.9** (back on the corner floor) | 6.2 |

Two reasons for rejecting it overlap:

- **A merge move is exempt from size order through `exempt_size_order`.** The 13.8 → 6.2 difference
  does not enter eval. `merge_big_side_bonus`, which looks at it instead of the exemption, is −0.50 for both
- **eval has no term for "is the big fruit on the corner floor".**
  `_corner_pocket_penalty` only looks at fruits **outside** the big fruit, but what lifts the peach here is
  on the inside (the orange at x=242), so both are 0.00. On the "floor lost by cascades" path measured above
  the fruit pushing in comes from the inside, so **this rule cannot catch it at all**

Swapping only move 40 to x=168 and playing to move 100 (with the same draws the total units on the board
are conserved by merges, so they match every move; only the shape differs), **the moves in a corner (touching both wall and floor)
go from 28/100 → 76/100**. As played, the peach lifts to floor 98, and by move 85
the biggest fruit moves to x=234 (wall 89), which is the type-A way of losing above.

**Tuning weights on the one position**: `BURY_WEIGHT` must drop all the way to 0 before the middle is chosen
(the 19.88 difference is the whole bury 20). Adding "penalize unless the biggest fruit touches both wall and floor"
flips this position at w=20 or above. **But that term was dropped at screening**
(→[Ideas that did not work](#ideas-that-did-not-work-dropped-at-screening)).
It is a classic case of **fixing one position does not move the policy**, so do not go tuning weights from here.

### Failure types

| type | n | content |
|---|---|---|
| A big fruit not on the wall | 4 | 803005/007/010/019. Median x of the big fruit 180-216, moves with wall ≤ 12 are 0-4% |
| B on the wall but lifted off the floor | 7 | 803000/002/003/004/008/009/017. Lifted in 33-100% of wall-anchored moves |
| C corner kept but ran out of moves | 8 | dies while keeping a corner melon for 65-199 moves |
| D corner watermelon | 1 | 803014 |

### The draws do not decide corner watermelons

Compared using the first 194 draws, aligned to the shortest game:

- **Whether a corner melon was made (11 games vs 9) does not correlate with the draws.** cherry / straw / grape /
  dekopon / orange rates, mean units and same-type run rate all have |t| < 1.6
- **Whether a watermelon was reached (5 games vs 15) differs only in the cherry rate**
  (22.6% vs 20.0%, t=3.39). **Mean units (total material) are the same, 6.168 vs 6.169**,
  so it is not "whether big fruits were drawn"
- What matters is the number of moves. r(steps, max_type) = **+0.85**, 291 moves for games that reached it / 218 for those that did not.
  The cherry rate correlates with steps across windows too (at W=50/100/150/194
  +0.47 / +0.61 / +0.49 / +0.54)

**The cherry rate is one of five types picked at n=20, so it is not established**
(the selection bias in →[How to measure](#how-to-measure-traps-we-keep-stepping-in)). The corner watermelon side is
n=1, and all this one game can say is "it was on the floor when it formed".
**What is certain here is that "looking for good or bad draws cannot explain whether a corner watermelon happens".**
What to look at is the path that loses the corner floor through cascade recoil, and the watermelon leaving the corner through merge recoil.

## Open tasks

**Policy (2026-09-24)**
- **Decide which arena judges tidiness rules.** Two rules (`foreign_aim`, `perch`) are flat or slightly positive to
  cut in the exact sim and cost 5-7% to cut under a +-10px error
  ([the error arena](#measured-the-foreign_aim-threshold-and-its-removal-2026-09-20)). Live play has release error
  of an unmeasured size, so an exact-sim-only verdict on such a rule answers a question live play does not ask

**Sim fidelity**
- **Fruits on a flat floor never stop rolling in the sim**, so 12.8% of drops run to `MAX_STEPS` and the board is
  exported mid-roll, then restarted at rest by the next drop. Early game it is ~40% of drops. Unresolved; it is a
  physics change and needs asking →[Where the frames of a drop go](#measured-where-the-frames-of-a-drop-go-and-how-alike-the-lookahead-boards-are-2026-09-23)

**Vision**
- `10.png`: similar-color mask fusion + a strawberry outside the frame. Needs a redesign of the cropping; worse value for effort than policy / held

## How to measure (traps we keep stepping in)

**Score noise is very large.** This is the biggest wall for improving the policy, and every attempt below
got buried here. Read this section before reporting numbers.

- The per-game standard deviation is ~1000-1200, and even in paired comparisons on the same seed the SD of the difference is 78-496.
  Seeing ±100 points as significant needs **n≈100**. Tens of episodes are not enough.
  It is faster to look for a proxy metric with lower variance than score
- **At the default n=50 only changes of ±7% (±164 points) or more are visible** (the measured SD of the difference
  is 560-600). This is a screen accepted knowingly, and changes that do not reach it are not added
  ([CLAUDE.md](CLAUDE.md#when-touching-the-policy-or-training)). Many 1-3% terms have been
  measured so far, and not one became significant. **Rather than raising n to catch them,
  it is faster to look for terms that move moves out of the band** (→[screen](#screen-on-does-it-escape-the-band))
- **Pairing barely helps (2026-08-21).** The score correlation between A and B on the same seed
  is **r=+0.11 / +0.18** (two measurements at n=300), a gain in SE of only 6-10%.
  Changing one move makes the board diverge, so even with matched seeds they are nearly uncorrelated.
  The point of pairing is not variance reduction but **matching the draw luck on both sides**.
  So **side A may be reused across variants** (`scripts/compare_b_only.py`)
- **Do not judge by a rise or fall in the mean alone.** `compare_policy.py` prints, per metric, the paired t value and
  95% CI (`src/util/stats.py`). A row whose CI crosses 0 says nothing at that n.
  When not significant it also shows "the n needed to speak to ±100 points"
- **Divide out the required n before running.** `compare_policy.py` prints the SD every time, so
  the material is always at hand. Doubling the sample while saying "it is underpowered"
  and rerunning just makes the ruler bigger for a distance it cannot reach
- Add `--out artifacts/xxx.json` to long runs to keep per-seed raw data.
  It is written before aggregation, so a bug on the aggregation side does not lose hours of work
- **The proxy metric was settled as `cascades` (number of moves with 3+ merges) (2026-08-17).**
  It ranked near the top in all three independent dumps, with sensitivity ratios 1.34 / 1.28 / 1.40 and r(score) 0.83, stable.
  It reduces n only by the sensitivity ratio (at 1.4x the required n is about halved), so it is no silver bullet.
  Selection is done with `scripts/analyze_ab.py <dump>` (ranks metrics by n_detect)
- **Do not use a proxy metric not validated against score as the basis for choosing weights.**
  The 3 rules whose weights were chosen by screening with home-made structural metrics (trapped count, inversion count)
  all came out "good" in screening, yet every metric was negative in the A/B
  (→[rules tried and reverted](#rules-tried-and-reverted-or-retired)).
  Picking the metric that looked best in the same dump is also selection bias
- **The inversion rate is unusable as a per-episode metric (n=24).** The correlation between the all-move mean inversion rate and
  score is **+0.36** (the reverse sign, dirtier means higher score), confounded with game length.
  Removing the confound with a fixed number of moves gives r = 0.00-0.12, uncorrelated (compare: `steps` r=0.95,
  `cascades` r=0.76). **Use it only as a per-move difference, "how much did one move dirty the board"**
- **Discount the numbers when truncation happens.** Truncated games are the ones that went long, so
  the better the change the more it is underestimated. **Natural game ends retaken after the fall calibration, n=60:
  mean 239 / median 234 / p90 290 / p95 303 / max 320 moves** (`eval_policy.py
  --max-steps 400` gives `truncated=0/60`). `--max-steps` truncates **0% at 320,
  5-10% at 300** (p95=303). The default 400 stays. At 200 it is 64%,
  **at 100, 100% are truncated** (the 08-03 accident was this). `compare_policy.py`
  warns if even one is truncated
  - Setting the cap needs the tail, not the mean, so `eval_policy.py` also prints quantiles.
    **With one run that has zero truncations, the truncation rate for any cap can be read from it**
    (do not rerun per cap)
- **Do not stratify by the outcome and compare the same outcome (regression to the mean).** Splitting into top/bottom by A's score
  and comparing A with B always shows "the top got worse, the bottom improved".
  To compare distributions, compare quantiles directly
- **The value of a single move cannot be measured with rollouts.** Changing the move from a position and playing
  to the end, the board diverges completely from there, so draw luck does not cancel. Even pairing on the same draw sequence
  only lowers the SD of the difference from 580 → 449. **Even the lowest-eval blunder
  cannot be told apart from the chosen move** (400 pairs, Δ+31.8, t=1.37, win rate 49.8%).
  The required n is about 850 pairs for a 31.8-point difference, and **over 10,000 pairs** for the real 8.4-point difference.
  To see a difference, work **per policy** (`compare_policy.py`) instead of per position
- Do not fix seeds (omitting `--seed` makes them random). Reusing fixed seeds makes a chance collapse
  easy to misread as "reproduced". Compare changes paired on the same seeds
- **The draw sequence does not predict score, so no covariate can buy power (2026-09-23).** Draws depend on the
  seed alone (`SimEnv.rng`), so a statistic of them would be a free CUPED-style covariate if it explained anything.
  Over every saved A/B row (6946 games, 85 policy groups, 1398 seeds, score z-scored within group; ridge on the
  type shares of the first 50 / 100 / 200 draws, their mean type and the same-type repeat rate; 5-fold CV **by seed**):
  **out-of-sample R^2 is 0.010 for score** (0.093 for steps). The cherry share of the first 100 draws, suspected at
  n=20 in [the corner watermelon traces](#the-draws-do-not-decide-corner-watermelons), correlates **-0.013** with
  score. **Score variance is the trajectory's chaos, not the draws** -- the same thing pairing's r=0.125 (median of
  42 A/B files) says. There is no cheap variance reduction left to find on the seed side
- **Score is survival, and survival has no early-death tail (2026-09-23).** On 1300 games of the current policy
  family (seven n=100 A/B files, both sides): score = 11.25 x steps - 284 at **r=0.974**; steps 5% / 50% / 95% =
  193 / 259 / 327, with no second mode below. Raising the worst 30% of games to the median would add only 7.1%.
  **Games end by filling the box at a steady rate, not by rare accidents**, so a change that avoids rare
  catastrophes has little to gain, and one that slows the fill on every move is what moves the mean

The measuring procedures themselves (how to plug in an A/B is in [CLAUDE.md](CLAUDE.md#when-touching-the-policy-or-training),
comparisons that do not dirty the working tree are in [git in CLAUDE.md](CLAUDE.md#git)) live there.
Only what can be trusted is written here.

## Settled: the tie band really is indifferent (2026-08-19)

**The most useful conclusion from the series of measurements on 08-19.** After four interventions to split the band all failed,
measuring the band itself settled it.

**A variant that deliberately shuffles the ranking inside the tie band randomly was measured at n=133**
(uniform noise in [0, 0.1) is added to held eval before sorting. The ranking outside the band does not change.
The noise is derived deterministically from the board, so it stays reproducible):

| Metric | A | B (band randomized) | Δ | t |
|---|---|---|---|---|
| score | 2111.60 | 2105.01 | −0.3% | −0.13 |
| steps | 218.4 | 217.7 | −0.3% | −0.18 |
| merges | 196.0 | 195.3 | −0.3% | −0.15 |
| cascades | 18.69 | 18.74 | +0.2% | +0.08 |
| max_type | 9.02 | 9.03 | +0.2% | +0.20 |

win/loss 68/65, paired difference −6.6 (SD of the difference 582). **Choosing at random inside the band loses
nothing.** The tie-break of the time (the third decimal of bumpiness) was doing no work and was later
[retired](#retired-bumpiness-height-variance-2026-08-21). What decides the order inside the band now is
`center_tiebreak`, but **given this result, do not look for meaning in that ordering.**

**The framing "the plateau is a defect" was wrong.** **Reordering** the band candidates **by the first-ply eval**
changes nothing. However the weights are tuned, ranking inside the band means nothing.

**But "the band candidates are equivalent" cannot be claimed (updated 2026-09-05).** What was measured here is
**a random reordering**, not the absence of a better one. In fact,
widening `HELD_TOP` from 2 → 8 and **ranking the candidates in the band with the next lookahead**
gave score +9.0% (n=250)
(→[Adopted: widen the lookahead to 8/16](#adopted-widen-the-lookahead-to-816-2026-09-05)).
**The band cannot be split by the first-ply eval, but it can be split by a deeper search.**
What this section closes is only "the road of splitting the band by tuning weights",
not the road of putting an order into the band itself.

### What the band actually looks like

Measured on 428 positions (move 60 onward, 6 seeds). Median 43 candidates.

- **The plateau is the norm.** Of 43 candidates, **9** are within eval 0.1 (11 at eps=0.5,
  14 at eps=2.0)
- **30% of the band is an artifact of candidate spacing, 70% is real.** Distinct landing outcomes in the band
  have a median of 2. In 31.8% of positions the band collapses to a single board (`CANDIDATE_STEP = 12.0` is
  simply finer than the physics resolution). The remaining **68.2% really contain 2 or more different boards, and
  22.0% contain 5 or more**. **But there are also positions where the spacing is too coarse**
  →[Candidate spacing and the merge window](#candidate-spacing-and-the-merge-window-2026-08-22)
- **Inside the band every large term is saturated.** Inside the band (eps=0.1) the only term that differs between candidates is
  the ideal part of `size_order`; bury / perch / foreign_aim / excess_same /
  the pair part of size_order are completely flat inside the band in 99.7-100% of positions
  (they do the job of knocking candidates out of the band)
  (→[Split composite terms into sub-terms](#split-composite-terms-into-sub-terms-2026-08-21). The original numbers in this section
  date from when `packed` existed and `perch` did not; they were retaken with the current terms)
- **Zero width does not mean "dead".** Measuring absolute values over all candidates (60 positions / 2660 candidates),
  bury is nonzero for 41.9% of candidates with minimum −80.0, foreign_aim 18.6% with minimum −100.0,
  size_order 70.3% with minimum −200.1, excess_same 69.8% with minimum −280.0.
  **These terms do the job of "knocking bad candidates out of the band", and the candidates left in the band
  are already all tied on those terms.** All of them are discrete "count × weight" quantities, so they saturate

### Interventions that tried to split the band and failed

| Intervention | Moves change | Escapes the band | Result | Why it does not work |
|---|---|---|---|---|
| Ladder rung bonus | 4.0% (w=80) | — | dropped at screening | 91.6% of positions have no candidate that extends the rungs. At a w that bites, firing is lost |
| Trapped-fruit penalty | — | 1.2-4.7% | dropped at screening | only 1.2% of positions (eps=0.1) have the trapped count move inside the band |
| `drop_ideal` w=0.004 | 51.4% | **6.3%** | null at n=133 | every changed move stays inside the band |
| bumpiness x4 (0.08→0.32) | 17.5% | **7.0%** | −1.3% at n=133 | same. The band shrinks from 9→6 but score does not move |

- **Ladder rung bonus**: the screening conditions were fixed before measuring (1: move change rate at least 3%
  2: rung distribution after landing shifts upward 3: the rate of taking merges at rung 3+ does not drop). Only
  w=80 satisfies 1, and there 3 collapses from 3/66 → **0/66**. Firing a rung drops it from 4→0, so
  **only firing moves carry −4w**. This term trades building a ladder against firing it,
  and the points are on the firing side. The position set is 428 positions from move 60 onward on 6 seeds
  (the set first taken at moves 1-60 had only 4 cases of rung 3+, seeing only boards before the mechanism
  engages. **A ladder is a shape that builds up after the floor fills, so an early-game set measures nothing**)
- **Trapped-fruit penalty**: defined as "a fruit squeezed left and right by bigger fruits with no same-type partner left"
  (`_is_nestled`). Even loosening the band to eps=2.0, a difference appears in only 4.7%.
  The median eval difference needed to split the band is 0.004: "a tiny addition would catch it, but
  there are almost no positions to catch". This is also why it did not work in the 08-18 A/B
- **`drop_ideal`** (= `|land_x − ideal_x(drop_type, sign)| × 0.004`): it passed the screen
  (median spread 24.9 inside the band, width > 1 in 71.7% of positions). **It looked good at n=25 but
  vanished at n=133** (score +10.0% t=1.79 → +2.7% t=1.10 / cascades +20.3% t=2.78 →
  +4.7% t=1.58). At n=133 the only metric whose CI does not cross 0 is `early_crown`, and it **favors A over B**.
  win/loss 64/69, median paired difference −8. The 64 wins average +526 against −381 for the 69 losses:
  **a shape that "widens the swing" rather than "makes it better"**.
  *It is worth recording that cascades, significant at n=25, vanished at n=133. A proxy metric only reduces the required n
  by a factor of 1.4, and does not justify n=25.*
  *Replaying one lost game (seed=982108) seemed to show the big-fruit cluster scattering, but it diverged on move 2,
  and pairing on the same 428 positions shows no difference in cluster spread (Δ +0.05, t=0.66).
  An example of how reading structural causation from a single trace goes wrong.*
- **bumpiness x4**: the minimal intervention of raising the weight of the only term that routinely moves inside the band.
  Multiplier and move change rate: x2 8.4% / x4 17.5% / x8 23.4% / x16 32.2%, and the band size
  shrinks 9 → 8 / 6 / 4 / 3. At n=133 score −1.3% (t=−0.49), CI [−135.0, +81.7].
  **There is no reason to move the existing 0.08**

**A wide band is a symptom, not the disease.** Making the tie-break deterministic with an arbitrary continuous quantity
just chooses in a different arbitrary way. The screen (does that quantity vary inside the band) is
**necessary, not sufficient**. Without traction it certainly will not work
(ladder, trapped), but with traction it does not necessarily work (ideal_x, bumpiness x4).

### Screen on "does it escape the band"

Since the inside of the band is indifferent, **"what fraction of moves change" is not a screen**. What to look at is
**the fraction of chosen moves that leave the original band**. `python scripts/band_escape.py`
(one physics pass + an analytic sweep, minutes). `drop_ideal` 50.2% → 6.3% and
bumpiness x4 17.5% → 7.0% in the table above verify its predictive power.

**Whether a new term is worthwhile can be read from the same table.** With the term added, looking at `x0.0` (cutting that term)
puts it on the same footing as the existing weights. The measurement when adding `_perch_penalty`
is an example ([measured](#measured-when-adding-a-new-term-perch-2026-08-20)).

#### Do not penalize board properties the current move cannot change (2026-08-21)

**Terms that do not escape the band share a shape: they measure "a board property the move cannot change".**
eval scores the post-drop board per candidate and compares them, so a term with the same value for every candidate
**just adds equally to every candidate and does not change the ranking one bit**. No matter how much you multiply the weight.

Shapes the dropped fruit itself creates (a new inversion in `so_pair`, the lid in `bury`, the shoulder in `perch`,
the fruit directly below in `foreign_aim`) change per move, so they can decide the ranking. How scattered the whole board is
does not change. **This one point explains the retired terms**:

| Term | What it measured | Does one cherry move it | Band escape |
|---|---|---|---|
| bumpiness (`_height_variance`) | variance of heights across the board | barely | capped at 7.0%, A/B null |
| big fruits not close enough (`bl_cluster`) | spacing between big fruits | no | ─, A/B null |
| same-type scatter (`same_type_pull`) | left-right scatter of same types | only when it is the same type | 0.7%, A/B −2.9% |

**Do not put `so_ideal` (deviation from the assigned seat) in this group.** With 0.0% band escape it looks the same,
but it drops for a different reason (→[Terms divided by an average](#terms-divided-by-an-average-thin-out-as-the-board-fills-2026-08-21)).
**It was nearly retired and then restored.**

**The idea of penalizing "same-type big fruits scattered left and right" fails for the same reason** (considered on 2026-08-21).
Two peaches split left and right stay split wherever the cherry is dropped, so
every candidate gets the same value. As a description of the board it is right, but it is no material for choosing a move.

On the same position set (275 positions, same types of tier ≥5 more than 150px apart across the center), splitting the difference between the best move
on the left half and the best move on the right half per term, what decides it is `perch` (contribution \|mean\| 32.9) and
`so_pair` (21.7), both looking at **the shape the fruit placed now creates itself**.
`corner_pocket` has zero left-right difference in 98.5% of positions (it fires only when the biggest fruit is wall-anchored).
**29.5% of positions are ties within 0.1 points between left and right**, and which side to grow is not in the current eval.

#### Terms divided by an average thin out as the board fills (2026-08-21)

**`so_ideal` was nearly retired and then restored. The screening was not looking at the early game.**

The ideal deviation in `_size_order_penalty` is `sum(|x - ideal_x|) / fruit count * 0.004`.
The denominator is the fruit count, so **the emptier the board, the stronger it is**:

| Fruits on the board | ideal term | relative to the 0.1 tie band |
|---|---|---|
| 1 | 1.367 | **13.7x** |
| 3 | 1.154 | 11.5x |
| 10 | 0.631 | 6.3x |
| 20 | 0.564 | 5.6x |

Both `band_escape.py` and the screening in `scripts/` default to **`--skip 60` (move 60 onward)**, and
**collect only the fully thinned-out late game**. There band escape came out 0.0%, but the early game was a different story.

Removing it breaks 4 tests in `test_policy.py`, and **in all 4 the chosen move becomes x=204 (the center of the board)**.
On a sparse board the only term left is `center_tiebreak`, and everything drops in the center.
`test_leaves_room_for_missing_rung_between_neighbours` had its order go from `[2,3,4]` to
**`[4,3,2]`, reversed**. `so_pair` needs at least two fruits to work, so the early-game size order
is made by this term alone.

**The early metrics of the A/B were saying so** (`so_ideal_off`, n=300):

```
score        2303.51 -> 2307.81  (+0.2%)  t= 0.13     ← final score does not move
early_score   237.05 ->  230.99  (-2.6%)  t=-4.12 *
early_crown    346.2 ->   340.9  (-1.6%)  t=-4.21 *
```

**Reading these two as "they do not correlate with score, so they are not proxies" and moving on was the mistake.**
Being unusable as a proxy is separate from the fact that early-game behavior changed.
**Read a significant early metric in itself as evidence that "something changed".**

The weight can stay as it is. Sweeping 0/5/10/30x of 0.004 at n=50 gave
`+0.2 / +1.2 / +8.1 / −1.5 %`. Only x10 jumping is noise, not an effect
(a real effect would grow along with the weight). A version applied only to the biggest fruit and one tier below is also null at −2.8%.

### The existing weights have no leverage

What decides which candidates enter the band is the large terms, so their weights were swept.
Below was retaken **after the fall calibration** (459 positions, 6 seeds, `--eps 0.1`, median band size 6).
x0.0 is with that term cut.

| Term | x0.0 moves change | x0.0 outside the band | x0.5 | x1.5 | x2.0 |
|---|---|---|---|---|---|
| perch | 27.7% | **27.7%** | 4.8% | 4.1% | 6.1% |
| bury | 17.2% | **17.2%** | 4.4% | 3.3% | 5.7% |
| foreign_aim | 16.1% | **16.1%** | 0.2% | 0.0% | 0.0% |
| size_order | 15.9% | 14.8% | 4.1% | 2.4% | 3.9% |
| variance | 58.2% | 12.9% | 0.4% | 0.4% | 1.1% |
| big_layout | 18.5% | 5.7% | 0.7% | 0.4% | 0.9% |
| excess_same | 3.3% | 3.3% | 1.1% | 0.2% | 0.9% |

- **There is still no leverage on the weight-tuning side** (at most 6.1%). Even
  `drop_ideal`, which changed 50% of moves, was null at n=133, so measuring this range finds nothing
- **The 3 terms that work (perch, bury, foreign_aim) all have "moves change = escapes the band".**
  That they act as binary filters of applies-or-not also shows from the cutting side.
  `foreign_aim` stays at 0.2% or less at both 0.5x and 2x; the weight 100.0 is so large that
  candidates it applies to are out of contention from the start
- **`variance` moves 58.2% for 12.9%, `big_layout` moves 18.5% for 5.7%.**
  Continuous quantities only swap candidates inside the band (`variance` was
  [retired](#retired-bumpiness-height-variance-2026-08-21) with this table as one reason. The table is kept as measured at the time)
- **`excess_same` gives only 3.3% even when cut.** Despite being a heavy penalty of 20.0 for 3+ of the same type,
  it barely decides the chosen move. It likely saturates by taking the same value for most candidates
  (the same shape as "discrete quantities saturate" in [What the band actually looks like](#what-the-band-actually-looks-like))
- **This table keeps its order and structure across the calibration that halved gravity (GRAVITY 2800 → 1400).**
  Before calibration it was perch 28.3 / foreign_aim 21.3 / bury 20.6 / big_layout 2.1 /
  excess_same 1.5%, so **whether there is leverage is decided by the shape of the policy, not by the physics**

**Conclusion: bootstrap is somewhere weight tuning cannot get out of.**
The inside of the band is indifferent, the weights deciding who enters the band have no leverage, new count terms do not move
inside the band, new continuous terms only move inside it, and the road of a deeper search was
measured and shelved on 08-17 (and adopted at n=250 on 09-05 →[Adopted](#adopted-widen-the-lookahead-to-816-2026-09-05)).
To go further it is either **the definition on the side that decides who enters the band** (not weights, but what counts as a penalty), or
an evaluator that sees differences the current features cannot (a learned value function).
This matches how [Policy (bootstrap) design](#policy-bootstrap-design) has positioned it from the start:
"a thin policy before RL".

### Remeasured through the two-ply decision (2026-09-14)

The table above cuts the band on the first-ply eval and was taken while only 2 held candidates got the next lookahead.
Since [8/16](#adopted-widen-the-lookahead-to-816-2026-09-05) a weight acts on both plies, so it was retaken with
`python scripts/weight_escape.py` (428 positions, seeds 910000-5, every third move, early game included,
two-ply band eps 0.1, median band size 4). Multiplier applied to both plies:

| Term | x0.0 | x0.25 | x0.5 | x2.0 | x4.0 |
|---|---|---|---|---|---|
| foreign_aim | **29.9%** | 2.3% | 0.7% | 0.0% | 0.0% |
| size_order | **24.3%** | 11.7% | 7.7% | 5.1% | **12.6%** |
| merge_big_side | 15.9% | 2.8% | 0.2% | 0.0% | 0.0% |
| pit | 14.7% | 8.9% | 5.6% | 5.8% | **12.4%** |
| perch | 11.9% | 7.0% | 4.0% | 5.1% | 8.6% |
| bury | 10.3% | 5.8% | 3.7% | 5.4% | 9.3% |
| bury_lone | 8.2% | 2.8% | 2.1% | 4.2% | 7.9% |
| score | 4.2% | 1.6% | 1.2% | 1.4% | 2.6% |
| excess_same / corner_pocket / valley_grow | ≤1.9% | | | | ≤2.3% |

- **Under two plies the continuous-ish terms do get leverage.** The first-ply table topped out at 6.1% for x0.5-x2.0;
  here size_order and pit reach 12% at x4 (still 5-8% at x2 / x0.5). The discounted reply adds the same term a second
  time on a different board, so a scaled term reorders more than it did on one ply
- **foreign_aim and merge_big_side are still pure filters**: cutting them moves 30% / 16%, any nonzero weight
  moves almost nothing. Tuning their level is pointless; only their definition or removal can matter
- Escaping the band is a necessary condition only (the learned V escaped 18.9% and was null). None of these was A/B'd yet

**Retaken on the y-aware valleys + size order 6.0 policy (2026-09-15)**: `weight_escape.py --seeds 8 --ply both`,
583 positions (seeds 910000-7), band median 4. `foreign_aim` is now split by whether the fruit below is bigger
(`_up`) or smaller (`_down`), and `next` scales `NEXT_DISCOUNT`:

| Term | x0.0 | x0.25 | x0.5 | x2.0 | x4.0 |
|---|---|---|---|---|---|
| foreign_aim_up | **30.2%** | 2.9% | 1.7% | 2.2% | 2.6% |
| size_order | **29.3%** | 11.8% | 7.4% | 4.6% | 8.9% |
| merge_big_side | 15.4% | 1.7% | 0.2% | 0.0% | 0.0% |
| next (discount) | 13.7% | 4.1% | 2.4% | 3.4% | 7.0% |
| pit | 9.4% | 5.5% | 3.8% | 3.6% | 9.1% |
| perch | 8.7% | 4.6% | 2.9% | 2.2% | 5.8% |
| bury / bury_lone | 7.0% / 6.2% | | | 3.9% / 2.6% | 7.0% / 5.3% |
| foreign_aim_down | **1.5%** | 0.0% | 0.0% | 0.2% | 0.2% |
| score / corner_pocket / excess_same / valley_grow | ≤3.4% | | | | ≤4.1% |

- **All of `foreign_aim`'s work is the "bigger fruit below" half.** Aiming at a smaller fruit's center is already priced
  by `bury`; cutting that half alone moves 1.5% and passes pytest, so it is dead weight but not worth an A/B.
  (It was started as an A/B before this screen finished and stopped at 16/50)
- **No nonzero multiplier reaches 12%** on the current policy; the adopted size order moved the ceiling down, not up.
  Weight tuning stays closed. `BURY_LONE_WEIGHT` 7.5 and `NEXT_DISCOUNT` 0.8 also fail one policy test each

**Measured: four of the top rows were A/B'd and none moved score (2026-09-16).** The line above says weight
tuning is closed on the screen; these are the A/Bs that make it a measurement. `compare_b_only.py`, side A
`baseline_yvso6_n100.json` offset 0, n=50 each, cap 400, 0 truncated. The screen was retaken on HEAD first
(425 positions, seeds 910000-5, band median 4) with `size_order` split into its `_pair` and `_ideal` halves, so
each weight could be swept alone.

| Variant | band escape | score | t | steps | cascades | max_type | win/loss |
|---|---|---|---|---|---|---|---|
| `PIT_WEIGHT` 8 -> 2 | 6.1% | 2626.3 -> 2625.1 (-0.0%) | -0.01 | -0.4% | -0.7% | -0.4% | 26/24 |
| `SIZE_ORDER_PAIR_WEIGHT` 6.0 -> 24.0 | 9.2% | -> 2570.7 (-2.1%) | -0.60 | -1.7% | -3.8% | -1.2% | 22/28 |
| `PIT_WEIGHT` 8 -> 32 | 8.9% | -> 2525.6 (-3.8%) | -0.96 | -2.8% | -4.5% | -1.5% | 24/26 |
| `BURY_WEIGHT` 20 -> 80 | 6.6% | -> 2658.0 (+1.2%) | 0.36 | +1.0% | -0.2% | -0.4% | 28/22 |

- **Nothing reached significance and three of the four lean negative.** The two with the highest band escape are
  the two that lost the most, so the ceiling is not "the screen could not see it"
- **`SIZE_ORDER_PAIR` x4 splits by phase**: `early_score` +0.7% (t=1.28) and `early_crown` +0.5% (t=1.30) against
  `steps` -1.7%, `merges` -2.0%, `cascades` -3.8%. Raising size order tidies the early board and pays for it in
  late survival, which is the same shape the rung position shows
  (→[A failing pinned test is not a screen](#a-failing-pinned-test-is-not-a-screen-2026-09-16))
- **`PIT` x4 vindicates the red test it fails.** Its first-ply breakdown on that position is identical to HEAD's,
  so the board eval had nothing wrong with it and only the reply flipped the move; the score still came out the
  worst of the four. A red pinned test is not a screen, but here it named the right variant
- **`size_order_ideal` is not tunable at all**: x2 moves 2.8% of moves and 0.2% out of the band. The half that
  does the work is `_pair`
- The 2026-09-15 line "no nonzero multiplier reaches 12% on the current policy" was already the verdict. These
  four runs cost about five hours and confirmed it. **Read the screen ceiling before spending a night on a weight**

### Measured: the foreign_aim threshold and its removal (2026-09-20)

The line above says the filters' level is not tunable and **only their definition or removal can matter**.
This is that measurement for `foreign_aim`, the term with the largest leverage in the repo (32.1% of picks
leave the two-ply band when it is cut, against 27.8% for `size_order_pair` and under 10% for everything else).

**The definition is one number**: `FOREIGN_AIM_CENTER_FRAC`, how far off the center below still counts as
"directly above", in units of that fruit's radius. A multiplier sweep cannot see it, and recollecting per value
costs a whole collection, so `foreign_aim_geometry` splits the geometry out of the penalty and the screen keeps
it per candidate. Every threshold is then analytic (425 positions, seeds 910000-5, held ply; the committed
0.20 reproduces the cached pick in all 425, which is the check that the reconstruction is right).

| frac | candidates filtered | moves change | escapes the band |
|---|---|---|---|
| 0.00 | 2.5% | 24.9% | **24.0%** |
| 0.10 | 10.4% | 17.2% | **16.2%** |
| 0.15 | 14.7% | 8.2% | 7.5% |
| **0.20 (committed)** | 17.7% | - | - |
| 0.30 | 25.7% | 13.9% | 3.8% |
| 0.40 | 33.4% | 26.4% | 7.3% |
| 0.60 | 47.5% | 39.5% | 13.4% |
| 1.00 | 69.3% | 54.1% | 26.6% |

**The threshold has more leverage than any weight.** Weight tuning tops out near 12% and was mostly 5-9% when
A/B'd; here both directions pass 7% within one step of the committed value. Definitions are where the leverage
is, and no screen in this repo looked at one before.

**Both directions are null** (`compare_b_only.py`, side A `baseline_yvso6_n100.json`, n=100 each, cap 400,
0 truncated, ~2.5 h each at `--workers 6-8`):

| Variant | escape | score | t | other |
|---|---|---|---|---|
| 0.20 -> 0.40 (wider) | 7.3% | 2620.1 -> 2606.1 (-0.5%) | -0.20 | `early_score` -1.1% (t=-1.66), cascades -2.4%, win/loss 52/48 |
| 0.20 -> 0.10 (tighter) | 16.2% | 2620.1 -> 2644.6 (+0.9%) | 0.33 | cascades +2.8%, merges +0.9%, steps +0.6%, **win/loss 59/41** |

- **The tighter side leans on every metric and on the head-to-head**, which is the shape that has fooled this
  repo twice ([the 8/16 n=8 preview](#adopted-widen-the-lookahead-to-816-2026-09-05), the RL n=50 read). The
  required n for the observed +24.4 at SD 739 is about **3500 episodes**. **Decided against, on the spot**: a
  gain that needs 3500 games to see is not worth a second band, and the fair reading of "+0.9% at n=100" is
  "smaller than this protocol can measure", not "positive"
- **Escape does not predict sign, only size.** 16.2% and 7.3% escape on the same term, one direction each, and
  both land inside the noise. Escape remains a necessary condition and nothing more

**Measured: cutting `foreign_aim` costs nothing in score and 6.5% of the early crown (n=100, 2026-09-20).**
The removal half of the question, never measured before (the 2026-08-21 night covered five other terms).
`FOREIGN_AIM_WEIGHT` 100 -> 0, same protocol and seeds as the two thresholds.

| Metric | A (kept) | B (cut) | delta | t | 95% CI |
|---|---|---|---|---|---|
| score | 2620.1 | 2635.1 | +0.6% | 0.22 | [-119.6, +149.5] |
| steps | 258.2 | 259.8 | +0.6% | 0.28 | |
| merges | 237.3 | 239.2 | +0.8% | 0.32 | |
| cascades | 26.44 | 26.94 | +1.9% | 0.62 | |
| early_score | 248.6 | 251.5 | +1.2% | 1.49 | |
| **early_crown** | **351.9** | **329.0** | **-6.5%** | **-6.96** | **[-29.4, -16.3]** |

**win/loss 50/50 exactly.**

- **The term does what it was written to do, and it buys no score.** Cutting it makes the pile stand
  significantly taller by move 30 -- t=-6.96, far the largest effect any metric showed in a night of A/Bs --
  while score, steps, merges and cascades all lean *positive* and the head-to-head is a dead tie. A 32.1% band
  escape, the largest in the repo, lands exactly on zero
- **This is the cleanest case yet of a structural metric that does not carry score.** The repo already says not
  to choose weights by home-made structural metrics
  (→[How to measure](#how-to-measure-traps-we-keep-stepping-in)); here a term visibly flattens the early board,
  by a margin no score effect ever reaches, and the score does not care
- **Not removed.** Null is not "better", the protocol rejects changes that do not reach significance, and a
  taller early pile is exactly the state that an aim error would punish
  (→[aim error](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15)), which this exact-aim sim cannot
  see

**Measured: under a +-10px release error the same cut costs 5.6% (n=100, 2026-09-21).** Both sides get the
error, so this is the arena and not the variant (`compare_policy.py --seed 322399`, both sides played because
the saved baseline is exact-aim).

| Metric | A (kept) | B (cut) | delta | t |
|---|---|---|---|---|
| score | 2107.9 | 1989.7 | **-5.6%** | -1.92 |
| merges | 193.4 | 183.2 | -5.3% | -1.98 |
| cascades | 20.66 | 19.26 | -6.8% | -1.93 |
| steps | 216.1 | 206.7 | -4.4% | -1.88 |
| early_score | 229.5 | 223.0 | -2.8% | -1.69 |

win/loss 44/56, score CI [-240.4, +4.1], required n 146.

- **The sign flips with the arena.** The same cut reads +0.6% with a 50/50 head-to-head in the exact sim and
  -5.6% with every metric negative under the error. **A term can be worth nothing in the exact sim and several
  percent in the arena live play is closer to**, which is the first measured case of the exact sim
  underestimating a term rather than merely being noisy
- **Every weight in this policy was tuned in the exact sim** (→[aim error](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15)),
  so this is not only about `foreign_aim`: any term whose job is to keep the board tidy against imprecision is
  measured in the one arena where imprecision does not exist. The other cuts measured null on 2026-09-20
  (`merge_big_side`, `bury`) were exact-aim only
- **Not significant at n=100 on its own; the planned n=50 band 2 was never run** (started and stopped twice;
  the old code saved nothing until the end, which is why `--resume` exists). It was overtaken by the run below

**Measured: on the folded policy, cutting `foreign_aim` under the error costs 7.2%, significant (n=150,
2026-09-23).** Fresh seeds (422399-), both sides played, +-10px on both sides, cap 400, 0 truncated, 108 min at
`--workers 12` (`artifacts/ab_aim_off_noise10_fold_n150.json`; the variant is `sim_env.AIM_NOISE_PX = 10.0` on
both sides and `penalties.FOREIGN_AIM_WEIGHT = 0.0 if enabled else 100.0` in `_apply_variant`):

| Metric | A (kept) | B (cut) | delta | t | 95% CI |
|---|---|---|---|---|---|
| **score** | 2152.9 | 1998.7 | **-7.2%** | **-3.22** | [-248.7, -59.7] |
| steps | 221.1 | 208.3 | -5.8% | -3.18 | |
| merges | 198.7 | 185.0 | -6.9% | -3.37 | |
| cascades | 20.95 | 18.71 | -10.7% | -4.06 | |
| max_type | 9.18 | 9.03 | -1.6% | -2.50 | |
| early_score | 236.4 | 224.4 | -5.1% | -4.36 | |

win/loss 60/90, **every metric significant**. With the pre-folding n=100 (-5.6%, t=-1.92) it is the same answer
twice, on independent seeds and two versions of the policy (not pooled: different policies).

- **Settled: the exact sim undervalues a term whose job is to keep the board tidy against imprecision.** The same
  cut is dead flat in the exact sim (+0.6%, 50/50) and costs 7% the moment releases are imprecise. **A verdict
  of "null in the exact sim" on such a term is a verdict about an arena live play is not in**
- **This bears on every cut measured in the exact sim**, including those of 2026-09-20/23 below, and on any
  deletion: **before deleting a rule because its exact-sim cut is null or positive, measure the cut under the error**.
  `perch` below is the second case: +3.3% exact, -5.1% under the error

**Measured: the other terms that had never been cut (n=100 each, 2026-09-20/21).** Same protocol and seeds,
side A `baseline_yvso6_n100.json` (side A of the pre-folding policy; see the baseline note under
[aim error](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15)).

| Cut | band escape | score | t | other |
|---|---|---|---|---|
| `merge_big_side` (0.5 -> 0) | 14.8% | 2620.1 -> 2593.4 (-1.0%) | -0.42 | steps -1.0%, merges -1.1%, cascades -1.7%, win/loss 50/49/1 |
| `bury` (20 -> 0) | 8.9% | 2620.1 -> 2598.6 (-0.8%) | -0.32 | steps -0.8%, merges -0.8%, cascades -0.7%, `early_score` identical, win/loss 50/50 |

**Both null and leaning negative on every metric, so both keep their place** by the same reading as the five
terms cut in 2026-08-21. `bury`'s `early_score` comes out identical to the last digit, so the term does nothing
in the first 30 moves at all. **Still never cut: `bury_lone`, `perch`, `pit`, `corner_pocket`.**

**`corner_pocket` is below what an A/B can see (2026-09-23).** On the folded policy (`weight_escape.py`, 469
positions) cutting it changes 1.9% of moves and **0.4% leave the two-ply band**, so no A/B was run: at that size
its removal is a no-op for score measurement, not evidence it is dead. The shape it guards is the rare, decisive
one of [the corner watermelon path](#the-floor-is-lost-on-cascade-moves), which no screen here can weigh.
`pit` 9.2%, `bury_lone` 6.0% and `perch` 3.4% escape at x0.00 on the same positions.

**Measured: cutting `pit`, `perch` and `bury_lone` on the folded policy (n=100 each, 2026-09-23).** Exact sim,
seeds 322399-, cap 400, 0 truncated. The `pit` run played both sides, and **its side A is the new saved side A for
the folded policy** (`artifacts/ab_pit_off_fold_n100.json`); `perch` and `bury_lone` ran B only against it
(27 min each at `--workers 12`). Each variant is one line in `_apply_variant`, the weight set to 0.0 on side B.
The `perch` error-arena run adds `sim_env.AIM_NOISE_PX = 10.0` on both sides.

| Cut | band escape | score | t | other |
|---|---|---|---|---|
| `pit` (8 -> 0) | 9.2% | 2565.9 -> 2633.8 (+2.6%) | 0.91 | steps +2.2%, merges +2.4%, cascades +1.0%, win/loss 53/47 |
| **`perch` (16 -> 0)** | 3.4% | 2565.9 -> 2686.3 (**+4.7%**) | **1.87** | CI [-7.6, +248.4]; steps +3.6% (1.72), merges +4.2% (1.81), cascades +3.4%, max_type +0.8%, **win/loss 59/41**; early metrics identical |
| `bury_lone` (15 -> 0) | 6.0% | 2565.9 -> 2543.4 (-0.9%) | -0.33 | `early_score` +0.8% (t=2.28) and `early_crown` +1.4% (t=3.34) significant, win/loss 52/48 |

- **`pit` and `bury_lone` keep their place** (null; `bury_lone`'s early columns say it changes the early game)
- **`perch` leaned positive on every metric**, so a replication band and the same cut under the +-10px error were
  declared before running (it was also the best of three cuts on one baseline, which carries selection):

| `perch` cut | n | score | t | other |
|---|---|---|---|---|
| exact, band 1 (322399-) | 100 | +4.7% | 1.87 | win/loss 59/41 |
| exact, band 2 (522399-, both sides played) | 100 | 2665.6 -> 2720.1 (+2.0%) | 0.85 | win/loss 57/43, every metric leaning up |
| **exact, pooled** | 200 | **+3.3%** | **1.93** | CI [-1.5, +176.4]; steps +2.6% (1.79), merges +2.9% (1.85); win/loss 116/84 |
| **+-10px error on both sides** (622399-) | 100 | 2301.8 -> 2184.0 (**-5.1%**) | **-1.77** | steps -4.0%, merges -4.7%, cascades -4.4%; win/loss 42/58 |

- **Kept.** Not significant in the exact sim even pooled, and it leans the other way by as much under the error.
  **It is the second tidiness rule with this shape**: `foreign_aim` is flat exact and -7.2% under the error, `perch`
  is +3.3% exact and -5.1% under the error. Reading the pooled win/loss 116/84 as a sign test would call the exact
  gain significant; the protocol is the paired t on score, and it is not

### Split composite terms into sub-terms (2026-08-21)

Of the 7 terms in the table above, `size_order` and `big_layout` are **sums of two rules of different nature**,
and measured coarsely one part's work is buried in the other's noise. They were split and remeasured
(459 positions, 6 seeds, median 43 candidates. The position set is built the same way as in `band_escape.py`, and
the sum of sub-terms was checked to match the real eval on every position).

**A term that does not spread between candidates cannot choose a move however its weight is tuned** (it vanishes in argmax).

| Term | candidate range (median) | all candidates equal | nonzero candidates | \|value\| mean |
|---|---|---|---|---|
| foreign_aim | 100.00 | 0.4% | 18.3% | 18.30 |
| perch | 48.00 | 9.6% | 80.8% | 94.01 |
| size_order pair | 48.00 | 1.1% | 73.8% | 34.93 |
| bury | 20.00 | 28.8% | 88.9% | 53.86 |
| size_order ideal | 0.36 | 0.9% | 75.4% | 0.30 |
| excess_same | **0.00** | **60.6%** | 69.2% | 41.10 |
| big_layout corner pocket | 0.00 | 77.8% | 19.8% | 24.09 |
| big_layout not close enough | **0.00** | **81.0%** | 16.0% | **0.14** |

- **`excess_same` "applies rarely but hits hard when it does".** Its median candidate range is 0.00, and
  in 60% of positions all 43 candidates are equal, but **in the remaining 39.4% it moves between candidates**. When it moves,
  its weight is a heavy 20.0 per excess fruit. Looking only at the median and reading "a constant offset, so dead"
  is wrong (it was read that way once and refuted by an A/B; see the [measurement](#measured-excess_same-was-kept-2026-08-21) below).
  The 3.3% band escape in the table above means "rare", not "powerless"
- **The not-close-enough part of `big_layout` has a |value| mean of 0.14 points.** Only 16% of candidates are nonzero, and
  "exempt for the diameter of the missing type" eats up almost all of this term's output. Its other half,
  the corner pocket, is rare with 19.8% nonzero but is a binary filter averaging 24 points. The coarse table's
  "moves 18.5% for 5.7%" was **these two seen separated**.
  Not-close-enough was later [put through an A/B and retired](#retired-big-fruits-not-close-enough-2026-08-21)
- **Every term that works is, without exception, a binary applies-or-not.** Continuous quantities only swap
  candidates inside the band and cannot push them out

**Restricted to inside the band (eps=0.1), no board penalty can make a difference.**

| Term | range inside the band (median) | all candidates equal inside the band |
|---|---|---|
| size_order ideal | 0.00 | 55.6% |
| big_layout corner pocket / not close enough | 0.00 | 83.5% / 85.0% |
| everything else | 0.00 | 99.7-100% |

**A term that can make a difference inside the band becomes a de facto tie-breaker, whatever you meant to write there.**
At the time of measurement that role was played by bumpiness (range inside the band 0.01, nonzero in every position), and on that
basis it was [retired](#retired-bumpiness-height-variance-2026-08-21). Now `center_tiebreak`
by definition always takes a different value per candidate, so it carries the role explicitly.
**When adding a new continuous term, check that it has not fallen into this position.**

## Measured: what decides size-order breaks (2026-09-14)

`python scripts/order_breaks.py --seeds 4 --min-gap 3` (seeds 910000-3, full games, HEAD policy). On each move where held
does not merge, the inversions **the landed fruit itself** creates are counted (summed type gap, same pair and valley
rules as `_size_order_penalty`), and the chosen move is compared on the two-ply value with the best candidate that stays under 3.

437 non-merging moves, **141 break the order by 3 or more**:

| | count | |
|---|---|---|
| no candidate stays under 3 | 75 (53%) | the board was already broken; the cause is earlier |
| decided by one term | 59 (42%) | next 13 / foreign_aim 11 / perch 11 / bury_lone 9 / bury 9 / size_order 3 / pit 2 / score 1 |
| tie (gap <= 0.1) | 7 (5%) | |

- **Order breaks are not ties.** Unlike [the 2026-08-18 blunder](#vertical-size-order-stage-gate-trapped-fruit-penalty-2026-08-18-reverted)
  (lost by 0.07), 95% of the avoidable breaks lose by a real margin; median gap foreign_aim 87.6, next 38.8, perch 37.8.
  So they can be moved, and the big fixed filters (foreign_aim 100, perch 16x) are what push fruit onto the wrong side
- **`_valley_flanks` ignored y (fixed, adopted below).** It took the nearest bigger fruit left and right by x alone, so a fruit
  dropped near the top became a valley wall, or the "partner in the same valley", of a fruit 300px below
  (seed 910000 move 174: a grape at y=110 exempts the grape at y=414 from size order and moves the penalty by 28).
  The same helper feeds `_size_order_exempt`, `_pit_penalty`, `valley_grow_bonus` and `_is_rung`.
  The y-aware fix (a wall must overlap the fruit vertically, a partner must share both walls) **alone** breaks
  more order (screen below); it only works together with a higher size-order weight

**Screens** (428 positions, seeds 910000-5, every third move, early game included; single thread; escapes = the
variant picks a move below the current two-ply band, eps 0.1; inversion = what the chosen fruit creates):

| Variant | moves change | escapes | inversion, all moves | inversion, changed moves | pytest |
|---|---|---|---|---|---|
| `SIZE_ORDER_PAIR_WEIGHT` 1.5 → 6.0 | 13.6% | **11.7%** | 1.78 → **1.05** | 7.53 → 2.14 | fails the rung test |
| size_order pair + ideal x4 | 18.0% | 11.7% | 1.78 → 1.05 | 5.75 → 1.73 | fails the rung test |
| size_order pair + ideal x2 | 8.4% | 4.4% | 1.78 → 1.50 | 4.14 → 0.81 | fails the rung test |
| `PERCH_WEIGHT` 16 → 4 | 8.4% | 6.5% | 1.78 → 1.61 | 4.39 → 2.33 | passes |
| `FOREIGN_AIM_WEIGHT` 100 → 0 | 31.8% | 29.7% | 1.78 → 1.83 | 2.65 → 2.79 | fails 2 foreign_aim tests |
| y-aware valleys | 20.1% | 17.8% | 1.78 → 2.30 | 3.85 → 6.45 | passes |
| **y-aware valleys + pair 6.0** | 23.1% | **20.3%** | 1.78 → **1.33** | 5.40 → 3.47 | **passes** |
| y-aware valleys + pair 3.0 | 20.6% | 18.0% | 1.78 → 1.83 | 4.88 → 5.15 | passes |

- **Raising size order gives up little merging.** Pair x4 gives up a merge in 2 of 58 changed moves (merge points
  228 → 174 summed over them). The cap from ["a quantity merging always worsens"](CLAUDE.md#how-to-write-a-rule)
  does not bind, because held-merging moves are exempt from size order
- **But even x2 reintroduces a fixed blunder**: `test_uses_the_next_rung_instead_of_roofing_a_small_fruit` roofs the
  strawberry again. The grape in the rung hollow is inverted against the dekopon one tier up, the roof makes both
  grapes "partners in a valley" and exempt. Skipping touching one-tier pairs in size order was tried to spare the rung;
  it breaks `test_inversion_costs_more_than_the_correct_order` and `test_drop_does_not_exempt_the_inversion_it_creates`
  and still roofs at x4, so it was reverted
- **The roof wins through the same x-only valley bug.** The roofing grape sits 114px above the orange, yet by x it is
  "in the valley" of the dekopon and orange with the other grape as its partner, so both grapes go exempt. With the
  y-aware valleys the rung test passes at pair 3.0 and 6.0. Each change alone is bad in its own way (y-aware alone breaks
  more order, pair x4 alone brings the roof back); together they pass every test, cut the inversion 25%, and on the
  changed moves take more merge points, not fewer (635 → 685, a merge given up in 2 of 99)
- Inversion is a home-made structural metric; fewer inversions is not evidence of score
  ([How to measure](#how-to-measure-traps-we-keep-stepping-in)). Only the combination was A/B'd; the other rows were not.
  To A/B one of them, plug it into `_apply_variant` on the current policy (the experiment branch was deleted:
  its side A was the pre-adoption policy)

### Adopted: y-aware valleys + `SIZE_ORDER_PAIR_WEIGHT` 6.0 (2026-09-14)

`compare_b_only.py`, side A = `artifacts/baseline_816_n250.json` (replayed on HEAD first: seeds 322399-400 match on all 5
metrics), cap 400, 0 truncated. **Two seed bands of n=50**, pooled:

| Metric | band 1 (offset 0) | band 2 (offset 50) | pooled n=100 | t | 95% CI |
|---|---|---|---|---|---|
| score | +10.2% (t=2.81) | +2.6% (t=0.66) | 2465.8 → 2620.1 **+6.3%** | 2.33 | [+24.3, +284.4] |
| steps | +8.7% | +2.5% | +5.5% | 2.46 | |
| merges | +9.1% | +2.8% | +5.8% | 2.35 | |
| cascades | +11.9% | +8.8% (t=1.95) | **+10.3%** | 3.32 | [+1.0, +3.9] |
| max_type | +3.4% | ±0 | +1.7% | 2.22 | |
| max_wm | | | +43.6% | 2.55 | |

win/loss 58/42. **Watermelons reached 39/100 → 56/100.** early_score +0.3% (t=0.67): the early game is unchanged,
the gain comes from surviving longer and cascading more.

- **Band 2 alone is not significant**, unlike [8/16](#adopted-widen-the-lookahead-to-816-2026-09-05) where both bands were.
  Every metric leans the same way in both bands (the learned V flipped sign), and the pooled n=100 is significant, so it was
  adopted on that. Band 2 was run *because* band 1 was significant, so the pooled +6.3% is likely biased up; +3-6% is a
  fairer reading. A third band (offset 100) was offered and not run
- **The committed code plays the A/B'd moves.** `_apply_variant` on c088f05 vs the committed constants and helpers:
  seeds 910100-2 × 120 moves, x / score / merges / every fruit repr compared byte for byte, identical
- One-ply cost is unchanged (1.81 vs 1.90 s on two late positions); `_has_partner_in_valley` recomputes flanks per
  partner, which is cheap next to the physics
- **Side A for the new policy**: `artifacts/baseline_yvso6_n100.json` is the B side of these two bands (seeds are the
  first 100 of `baseline_816_n250.json`). `baseline_816_n250.json` is now stale

## Measured: aim error costs a fifth of the score (2026-09-15)

`choose_x` scored every candidate as if the fruit left exactly on the aimed column. The real game stops aiming
anywhere inside `LOOK_TOLERANCE` 4px, up to `CROSS_STOP` 10px after an overshoot and `EDGE_TOLERANCE` 18px at the
walls, and detection adds its own error. `SimEnv.AIM_NOISE_PX` (uniform release error, its own RNG stream so the
draws stay paired) measures what that costs.

**±10px error on the y-aware valleys policy** (`compare_b_only`, side A `baseline_yvso6_n100.json` offset 0, n=50):

| Metric | exact | ±10px | Δ | t |
|---|---|---|---|---|
| score | 2626.3 | 2086.9 | **−20.5%** | −6.21 |
| steps | 258.7 | 214.3 | −17.2% | −6.09 |
| cascades | 26.42 | 20.38 | −22.9% | −5.98 |
| max_type | 9.60 | 9.04 | −5.8% | −6.15 |
| early_score | 246.6 | 226.4 | −8.2% | −4.32 |

win/loss 9/41. **Bigger than any policy change ever measured here**, and in the direction live play pays.

**Even ±4px (the plain tolerance) costs 10.8% with `AIM_SPREAD` 7 on** (side A
`baseline_spread7_n50.json`, n=50): score 2663.1 → 2375.8 (t=−3.06, CI [−476, −99]), steps −9.1% (t=−3.18),
cascades −10.2%, win/loss 19/31; early_score −1.1% (t=−0.66), so the cost builds up over the game. A few px
of release error change which way fruit rolls and what merges, so **the sim's exact-aim numbers overstate
live play by 10-20% even after the spread**. The error-free policy under ±4 was not run.

**`AIM_SPREAD` (kept, default 0.0).** Held eval is the mean over x−`AIM_SPREAD`, x, x+`AIM_SPREAD`. The numbers below are 7.0 (equal weights on ±7 match the variance of the
±10 error); the board, real-game score and lethal check stay those of x, and the next reply stays exact.
Cost 1.00 → 1.26 s per move (6 late positions, one process).

| Arena | n | score | t | other |
|---|---|---|---|---|
| ±10px, band 1 (side A = the ±10 run above) | 50 | 2086.9 → 2307.7 **+10.6%** | 2.21 | win/loss 27/23 |
| ±10px, band 2 (seed 231719, `compare_policy`) | 50 | 2173.2 → 2279.0 +4.9% | 1.20 | every metric leans +, win/loss 31/19 |
| **±10px, pooled** | 100 | 2130.0 → 2293.3 **+7.7%** | **2.46** | CI [+31, +295]; steps +5.5% (2.15), merges +6.8% (2.39), max_type +2.0% (2.47), watermelons reached 18 → 30 |
| exact (side A `baseline_yvso6_n100.json` offset 0) | 50 | 2626.3 → 2663.1 +1.4% | 0.38 | CI [−160, +233]; **early_score −3.4% (t=−2.37)**, early_crown −1.5% (t=−2.40) |

- **It recovers about a third of the loss under the error and costs nothing measurable without it.** Band 2 alone is not
  significant, the same shape as [y-aware valleys](#adopted-y-aware-valleys--size_order_pair_weight-60-2026-09-14), so
  read +4-8%. The early game loses a little in the exact sim: precision merges that only work dead on the column are given up
- **It is off by default (2026-09-15).** Live play takes the aim as exact, like the sim, so the gain above is not taken:
  the win is measured against a ±10px error that live play has not been measured to have. With 0.0 the columns are not
  computed and play is byte-identical to before it existed (seeds 910100-1 × 120 moves against 223bfd4). Turning it on
  costs 1.00 → 1.26 s per move
- **It was not screened by band escape.** The screens cut the band in the exact sim, and the claim is about a different arena
- **Positions built to pin one decision get blurred by the spread**: a gap one dekopon wide also scores the drops that close it
  (`test_leaves_room_for_missing_rung_between_neighbours`), and the rung hollow sits 7px from a foreign center, so the
  roof, which lands the same over 309-372px, wins (`test_uses_the_next_rung_instead_of_roofing_a_small_fruit`).
  The tests pin what the board terms want
- `foreign_aim` is a penalty on the aimed column, not on the landing, so the mean also prices "within 7px of a foreign
  center". Nothing was measured about whether that part helps or hurts
- **The measured policy and the committed one were checked to match**: 223bfd4 with the A/B's runtime rewrite vs the
  constant committed at 7.0, seeds 910100-2 × 120 moves byte for byte, identical (plain 223bfd4 differs from move 5 on)
- **Baselines**: `artifacts/baseline_spread7_n50.json` is the spread-7 policy in the exact sim (50 seeds), and the
  B sides of the runs above are in `artifacts/overnight0915/` for anyone remeasuring the error.
  **`artifacts/baseline_yvso6_n100.json` stopped being side A on 2026-09-23**, when
  [folding the lookahead](#measured-where-the-frames-of-a-drop-go-and-how-alike-the-lookahead-boards-are-2026-09-23)
  changed the moves (null on score, win/loss 24/26, so different games). Every run that reused it is still valid
  against the policy of its own day. **The new side A for the folded policy is side A of
`artifacts/ab_pit_off_fold_n100.json`** (seeds 322399-, n=100, cap 400; recorded 2026-09-23 on master 924d2e1 + an
`_apply_variant` that leaves side A untouched)

**Settled: everything stays exact-aim** (`sim_env.AIM_NOISE_PX` 0, `policy.AIM_SPREAD` 0, 2026-09-15). Every earlier weight
was tuned in an exact sim, and the error distribution of real play is unmeasured (only the tolerances are known), so ±10 is a
guess and not a yardstick to switch to. Both knobs stay for remeasuring: set them from `_apply_variant` (the error on both
sides, the spread on side B only), as the runs above did. Tests are exact-aim too, and
`test_aim_spread_is_off_by_default` fails if the toggle is committed on.

Not measured: whether a wider spread, or one that widens at the walls (`EDGE_TOLERANCE` 18px), does better.

## Candidate spacing and the merge window (2026-08-22)

At move 37 of seed=871514, the cascade (cherry→straw→grape) that recovers a cherry buried under a strawberry
was rejected, turning two apples into a pear instead and wedging the cherry between the peach and the pear.
The cause is **candidate generation**, not weights, but **the fix of making the spacing finer was
measured and reverted**. What is kept: the 2 wrong hypotheses, the cost-effectiveness of the spacing, and the remaining misses.

### A wrong hypothesis: it is not "prioritizing merges too much"

| Hypothesis | What was measured | Result |
|---|---|---|
| Remove the merge points (`score`) from eval | `score x0.0` on the `band_escape` cache, 466 / 464 positions | escapes the band **1.7% / 2.8%**. The same move is chosen on the position in question too |
| Raise `SIZE_ORDER_PAIR_WEIGHT` | swept ×1-×30 on that one position | same move up to ×3, and from ×6 **a move that throws away the 21-point pear and does nothing**. The intended move is not a candidate, so it never appears |

That the bonus side is not working is the flip side of
[the bonus side of eval is not the bottleneck](#investigated-the-bonus-side-of-eval-is-not-the-bottleneck-2026-08-17).
Merging removes fruits and lifts penalties wholesale, so **lifting penalties stands in for the bonus**.
Both the adding side (`FRAGMENT_WEIGHT`) and the removing side (`score x0.0`) arrived at the same conclusion.
**This line is not dug any further.**

The size_order side has the same shape as "1.5 → 9.0 is dead" in [Ideas that did not work](#ideas-that-did-not-work-dropped-at-screening).
The board-wide pair count does not move with where one fruit goes.

### Measured and reverted: `CANDIDATE_STEP` 12 → 3

**The coarsest uniform spacing that fixes the move is 3.0** (357 falls in the window [357.0, 359.0]; neither 6 nor 4 reaches it).
It was added, measured and **reverted**.

- Cost went from **248 → 540ms** per move (2.2x)
- n=5 (A=12 / B=3, `--max-steps 400`): score 2460.60 → 2475.20 (+0.6%, t=0.11,
  CI [−339.5, +368.7]), merges +1.3%, cascades ±0, max_type ±0, steps ±0,
  win/loss 4/1. **n=5 is far below the default screen of n=50 and score cannot be judged**
- Paying 2.2x while it cannot be judged slows both A/B and training by that much. **Not worth the slowness**
- The position is kept in `tests/test_policy.py::test_reaches_a_same_type_partner_under_a_roof` as
  a **strict xfail**. It fails once fixed, so a different fix will be noticed

### Remaining misses: the 1-3px window (unresolved)

262 positions on 5 seeds (move 6 onward, 3+ fruits) were redrawn at 1px and compared with the best in the candidate set.

- **In 31 cases (11.8%), a move not among the candidates is better by 0.1 or more.** Max eval difference 28.5.
  Most misses are merges (19 of 27 in a separate measurement redrawn at 2px)
- The **window width of that move has a median of 3px, 68% are 3px or less** (9 are only 1px). The window width over all positions
  has a median of 38px, so only exceptional positions are this sharp
- Recovered per spacing: 8 → 7/31, 6 → 16/31, 4 → 12/31, **3 → 20/31**, 2 → 25/31.
  **A uniform grid is left to the luck of "does it hit a 2px window"**, which is why 4 does worse than 6
- Cost per move (average of 10 positions): 248ms at 12, 346ms at 6, **540ms at 3**, 733ms at 2
- Refining only around same-type fruits (scanning an approach band of ±1.3×contact distance at 4px) was measured too.
  Cost +21% for 10/27 recovered (separate 2px-based measurement). Worse than uniform 3.0, so not adopted

**The direction of finer spacing stops here.** Even at 3.0, 11/31 remain, and chasing them means 2px or finer,
but `SimEnv` uses the same physics as `choose_x`, so **aiming at 1-3px windows
cannot be told apart from overfitting to the sim**. Aiming on the real machine has no such reproducibility, and
**a sim A/B cannot detect this overfitting** (both A and B run on the same physics).
To make it work, go the side of robust evaluation that "chooses moves surviving an x a few px off",
which can be done without adding candidates (it **penalizes narrower windows**, so it works
in the opposite direction of aiming at narrow windows).

## In progress: big draws and ladders after the floor fills

After the floor fills, placing big draws such as orange / dekopon on the small side crushes the fruits below and
the board collapses. **`packed_small_side_penalty` was retired on 2026-08-19**
(→[Retired: packed_small_side_penalty](#retired-packed_small_side_penalty-2026-08-19)).
What stops this harm now is `_bury_penalty`.

**The ladder** (a pear next to the inside of a corner peach, an apple and an orange on the **shoulders** of those two, and the final orange
firing a 4→5→6→7 cascade) is a shape that arises naturally as a result of this placement rule.
`src/ladder.py` has only detection written, and **has never been called from the production path**
(only `tests/test_policy.py` calls it). It is kept as groundwork for using it in move selection.

- **Firing needs no guidance**. Once a ladder is built, `choose_x` ties with the best of an exhaustive
  sweep over x. Adding candidate x for firing was a no-op (removed)
- **`FOREIGN_AIM` is unrelated to the ladder**. The rungs sit on shoulders, so this penalty does not apply
- **`_size_order_penalty` is not in the way either**. Measured on ladder boards it is only 0.14-0.49
- **Without a filled floor the shape does not hold**. The pear is pushed out like a wedge and self-destructs, and wherever you drop
  you get only one rung (15 points). Filling the floor to the right edge gives 100 points. A filled floor is a gate condition
- **The bottleneck is building it**. A board with all 4 rungs appears only 12 times in 720. Writing a rung as a condition of "a move
  that drops and places it" is a poor approach (draws go up to orange; pear and apple can only be made by merging).
  Rewarding the rung count directly was also measured and shelved
  (→[Interventions that tried to split the band and failed](#interventions-that-tried-to-split-the-band-and-failed))
- The small-side room check confirms with an actual `simulate_drop`, not just the geometric gap width
  (`_small_side_room_ok`). Fixed a bug that judged a gap blocked by a roof as having room

## Investigated: how the board collapses (2026-08-18)

6 games were traced and counted per move (deterministic per-position quantities, so not
subject to score noise). The policy of "not breaking the board matters more than score" was reversed
in the weighting of the penalties.

**Symptom**

- **The inversion rate of horizontal size order goes from 10% early to 40-50% late**. 50% is complete disorder
- **Vertically it was lawless from the start**. Of 23079 vertically stacked pairs, 47% have "the upper one bigger".
  `_size_order_penalty` only looked at `a.x <= b.x`, and there was not a single vertical rule
- cherry / strawberry are the main culprits (+1.25 / +1.57 pairs per move). Only orange recovers, at −0.93
- **Clean moves are among the candidates. The evaluation rejects them**: for cherry, a non-dirtying move is a candidate
  in 97% of positions, yet it is actually chosen in 64%. 2.85 pairs missed per move

**What was beating size order** (in positions where a clean move was rejected, chosen move − clean move)

| Term | difference | rate of being the deciding factor |
|---|---|---|
| `bury_block` | **−7.43** | 35% |
| `FOREIGN_AIM` | −6.12 | 6% |
| valley growing | −1.04 | 35% |
| `sizeord` | −0.03 | 16% |

Converted, one inversion pair ≈ eval 4.91, whereas `bury_block` is 14.0 at type gap 1 and
`FOREIGN_AIM` is 100.0. **`sizeord` effectively does not distinguish dirty moves from clean ones.**

- `bury_block` fires on 51-72% of small-side candidates, and **66% of the pairs it protects already
  have a bigger fruit wedged between them and cannot merge**. 83% are more than 3x the contact distance apart
- Valley growing: **100% of its 1642 firings land on the big side**. 97% are "a same-type fruit is in the valley but
  this move does not merge", that is, moves that stack next to that fruit
- The `_size_order_exempt` exemption is an accomplice. Removing every exemption only takes it from 4.91 → 6.20 per pair

**Facts picked up as a by-product** (they remain even though the rules were reverted):

- Counting the inversion rate only by the left and right of each pair is not enough. **A fruit in a valley should be counted as
  out of place with respect to both walls** (reusing `_valley_flanks`). This error was
  detected by `test_grows_valley_fruit_when_held_and_next_are_one_smaller`.
  **The test was right and the metric was wrong**
- Using only the presence of a valley to judge the board state does not work. With 8+ fruits there is always a valley, so it is always true.
  The inversion rate including valleys, by fruit count, is 98% / 70% / 48% / 16% / 3% (fruits 0-3 / 4-7 / 8-11 / 12-15 / 16+)
  and keeps a gradient

**Settled: floor-filled is judged by the draw (2026-08-19)**

The threshold of `_floor_packed` changed from a fixed orange diameter to the diameter of the draw.
`packed_small_side_penalty` is its only caller, and through `PACKED_BIG_DRAW_MIN_TYPE`
**it runs only for dekopon and orange**. The old threshold was the fixed orange diameter of 77.1, so
the orange side was already correct and only dekopon (diameter 59.6) was off.

- The floor-filled rate before the change (8 seeds × 40 moves) was **43.8%** at 3-5 fruits and **89.5%** at 6-8.
  A board merely lined up in a row counted as filled for a dekopon draw
- Swapping old and new and running `choose_x` both ways on the same positions (6 seeds × 60 moves),
  **356/360 moves match (98.9%)**. Penalty firings went 1445 → 1219 (**−15.6%**)
- **No A/B was run.** A 1.1% change in moves is buried in score noise at n=25.
  A change that fixes a wrong premise; it makes no claim of moving the score

## A failing pinned test is not a screen (2026-09-16)

**Dropping a variant because a test in `tests/test_policy.py` goes red is circular reasoning.** Escaping the
band *means* the chosen move changes, so every variant strong enough to be worth an A/B changes a move
somewhere, and some of those positions are pinned by tests. "It failed a test" restates "it changed a move".

This has already cost measurements. The screen table in
[What decides size-order breaks](#measured-what-decides-size-order-breaks-2026-09-14) dropped
`size_order pair + ideal` x4 and x2 with "fails the rung test", and they were never A/B'd.

**What the red test is worth**: it points at one position. Lay that position's candidates out with eval broken
down per term (the procedure in
[Do not run an A/B while obvious blunders remain](CLAUDE.md#do-not-run-an-ab-while-obvious-blunders-remain)) and the two
cases separate cleanly.

**Both x4 variants of the 2026-09-16 screen fail the same test**
(`test_uses_the_next_rung_instead_of_roofing_a_small_fruit`, the grape roofing the strawberry at move 72 of
seed 890270) **for different reasons**:

| x | roofs | held eval | `bury_lone` | `size_order_pair` |
|---|---|---|---|---|
| 240.0 (the rung hollow) | no | **-71.21** | -15.00 | **-36.00** |
| 300.0 (the roof) | yes | -74.26 | -30.00 | **-24.00** |

- **`SIZE_ORDER_PAIR_WEIGHT` 6.0 -> 24.0 is a definition error.** The rule scores the rung hollow, which is the
  move that keeps the board alive, as the *dirtier* of the two (-36 against the roof's -24). At 6.0 the
  `bury_lone` difference of 15 still outweighs it; x4 opens the size-order gap to 48 and the roof wins. Raising
  the weight amplifies a rule that has the sign backwards on this shape. Sparing the rung by skipping touching
  one-tier pairs was tried and reverted (it breaks `test_inversion_costs_more_than_the_correct_order` and
  `test_drop_does_not_exempt_the_inversion_it_creates`), so the fix is not that. Refunding only the dropped
  fruit's own inversions keeps both tests green and clears the screen, and **still did not pay**
  (→[Refunding size order on a drop that fills a next rung](#measured-and-dropped-refunding-size-order-on-a-drop-that-fills-an-existing-next-rung-2026-09-18))
- **`PIT_WEIGHT` 8.0 -> 32.0 has nothing wrong on the board.** Its first-ply breakdown is *identical* to HEAD's
  here — `pit` contributes 0.0 to every candidate, because `PIT_MIN_GAP` already exempts a wall one tier up —
  and the board eval still prefers the rung by 3.05. The move flips through the reply evaluation alone. There
  is no board-level reason to trust the test over the score, so it goes to the A/B

**If a variant wins the A/B with the test still red, it still cannot be committed as is.** The test records an
earlier judgment about that position and the score contradicts it. Decide which to keep, deliberately, and
record the decision here.

## Rules tried and reverted or retired

### Measured and dropped: refunding size order on a drop that fills an existing next rung (2026-09-18)

**Closed on 2026-09-20, gated and ungated.** `_size_order_penalty` reads the board as a picture, so it charges a
fruit for sitting on the big side even when it is filling the one hollow that keeps the board alive; `_pit_penalty`
(`PIT_MIN_GAP`) and `_perch_penalty` (`PERCH_RUNG_MAX_GAP`) already spare that shape. `rung_landing_relief`
refunds the inversions of **the fruit this move dropped**, and only when it came to rest in a hollow whose walls
were **already one tier up before the drop** (reading them on the post-drop board would let a fruit count a wall
it built itself, the loophole `_size_order_exempt` names at move 9 of seed=49140). A refund, not an exemption, so
the screens can sweep it as its own term. The code is kept as the tag `archive/rung-refund-gate` (not a branch:
it is closed, but ~90 lines are not worth rewriting if someone wants to read it).

| Version | band escape | score (n=100) | t | early_score / early_crown |
|---|---|---|---|---|
| ungated | 10.2% | 2620.1 -> 2667.7 (+1.8%) | 0.64 | **-1.3% (t=-2.08) / -1.3% (t=-2.92)** |
| gated at 10 fruits | 5.0% | 2620.1 -> 2637.9 (+0.7%) | 0.29 | **identical to the last digit** |

- **The gate was built from the diagnosis and it worked exactly.** Early boards have few fruits, so one fruit's
  pairs are a median **48% of the board's whole inversion charge** against 24% late, while the defect's leverage
  is late (median candidate range 48.0 eval against 15.0). Gating on the pre-drop fruit count at 10 drops the
  early half's band escape from 10.5% to **0.0%** while the late half keeps 6.6% of its 10.1%, and asking both
  policies at every position along the rule-off line gives **0 of 240 early picks changed**. The A/B's early
  columns then came out identical, not merely insignificant
- **And the score still does not move.** Removing the early damage did not release a gain, so there was none to
  release. Required n for the gated +17.8 at SD 611 is about **4500 episodes**: decided against, not shelved
  (win/loss 48/52, so the direction is not even consistent)
- **Escape is flat in fullness** (8.8% / 10.7% / 10.0% / 11.4% over the 0-7 / 8-11 / 12-15 / 16-19 fruit buckets),
  so the gate halves the escape proportionally rather than cutting a region where the rule does less
- **The policy's own terms agreeing with a change says nothing about score.** On the 50 positions where the
  ungated rule changed the pick, the new move was cleaner on *every* other term at once (perch -49.9 -> -41.3,
  bury -43.6 -> -41.6, pit -26.7 -> -25.0, merge points unchanged in all 50). It still measured null
- **It never fixed a visible blunder**, only widened a margin HEAD already had (move 72 of seed=890270, 3.05 ->
  21.05). The defect was latent, which is why no single position could have shown any of this
- **Trap: this section used to say the branch was "kept unmerged" and the branch was gone.** The commits survived
  only in the reflog. Check that a branch a section names still exists before planning around it

### Measured and dropped: continuous corner and height terms (2026-09-05)

The homework from V's features was "corner geometry dies as a binary but lives as a continuous quantity".
**The conclusion is the opposite.** `band_escape.py`, 6 seeds x 240 moves, `--skip 60`, 485-498 positions:

| Term | median candidate range | escapes the band | tuned up |
|---|---|---|---|
| `big_floor` (biggest fruit to the floor) | **0.12 px** | 2.8% | 8.6% even at x50 |
| `big_wall` (biggest fruit to the big-side wall) | **0.11 px** | 1.2% | 4.4% even at x50 |
| `crown_height` (crown to the floor) | 27.7 px | 1.9% | **16.7% at x20** |

- **`big_floor` / `big_wall` have nothing to move.** Their value differs between candidates in 99.8% of positions
  and changes 20.1% of moves, but the median difference is 0.12px and it passes 1px in under 30%. **The biggest
  fruit barely moves whichever candidate is dropped**: that is jitter, not a choice. This is why the tie rate has
  to be read next to the range
- **`crown_height` has room to move and still cannot be added: a weight that splits the band rejects merges.**
  A merge always raises the crown (two cherries -> straw is +13px), so at x20, where 16.7% escapes,
  `test_prefers_same_type_over_empty_low_column` fails; at a weight that cannot overturn a 1-point merge
  (w < 0.036) under 2% escapes. **The two conditions do not overlap**, so "no term looks at absolute height any
  more" cannot be filled by an unconditional height penalty
- **Narrowing the firing condition gets past that and still did not pay.** `crown_danger` (depth below
  `CROWN_DANGER_Y` 70.9 only) is 0 on low boards, so it rejects no merges and every test passes; it escapes the
  two-ply band **12.4% late**, on par with `bury`. **A/B at n=250: score -0.6% (t=-0.51)**, win/loss 124/122/4.
  The first n=50 read +2.9% with every metric positive and the remaining 200 came out -1.4% -- **signs lining up
  at n=50 is no substitute for significance**
- All three are reverted. **Still open**: `_corner_pocket_penalty` looks only outside, and nothing stops
  [the corner floor being lost to cascade recoil](#the-floor-is-lost-on-cascade-moves) (11 of 1751 moves, 0.6%).
  At that frequency neither band escape nor an A/B can see it, so it would have to be added as a per-position
  defect fix like [`_pit_penalty`](#measured-when-adding-a-new-term-pit-2026-08-23)

### Measured and dropped: landing walled off from the partner (2026-08-30)

`blocked_partner_penalty`: a binary 20.0 when **every** same-type partner of the fruit that just landed is walled
off sideways by fruits at least `PIT_MIN_GAP` tiers bigger. Written for the supply-side hole the fossils named
(fruits sitting 50+ moves had a partner on the board in 66.1% of moves), a shape no existing rule reads --
`_bury_penalty` looks at roofs, `_pit_penalty` at valleys walled on both sides, `_corner_pocket_penalty` only at
corners.

- **Dropped on the screen**: 1.2% band escape at `--skip 60` and 0.9% at `--skip 0`, under a fifth of a term
  already known to be null, so no A/B was run
- **The reason it died is the lesson.** It fires on 23% of candidates and **splits the candidates of 45% of
  positions**, yet it splits **0.0% of the positions inside the tie band**: it only separates candidates that
  other terms have already settled. **Neither a high firing rate nor "it differs between candidates" is a
  screen. What counts is whether it differs inside the band**
- **If the same rule is written again, make the wall 2 tiers from the start.** At "every bigger fruit is a wall"
  the correct move into a rung hollow counted as blocked and
  `test_uses_the_next_rung_instead_of_roofing_a_small_fruit` failed -- the same line `PIT_MIN_GAP` and
  `PERCH_RUNG_MAX_GAP` already draw

### Measured and dropped: making a bury with type gap 1 cheaper (2026-08-23)

`_bury_penalty` fires from type gap 1 while its mirror `_perch_penalty` ignores gaps below `PERCH_MIN_GAP` 5, so
the type-gap-1 roof was given its own weight and swept.

- **There is no window.** Two positions demand opposite weights: at 8.0 or more move 16 of seed=212721 wedges a
  strawberry into a pit, at 7.0 or less move 72 of seed=890270 roofs a small fruit
  (`test_uses_the_next_rung_instead_of_roofing_a_small_fruit`). **What differs is not the roof but the escape
  route**: 890270 has a rung hollow and 212721 has none
- **The A/B** (n=50, B does not count type-gap-1 lone roofs): score +0.6% (t=0.17), win/loss 28/21/1, while
  `early_score` +2.4% (t=2.29) and `early_crown` +1.6% (t=3.29) are significant and the five worst seeds all lose
  a watermelon (max_type 10 -> 9). Moves clearly change, score does not. Side A is `artifacts/ab_bury_lone_gap.json`
- **Lesson**: a term losing a two-way choice **does not mean the losing side's weight is wrong**. Check first
  whether another position with the same firing condition demands the opposite

### Measured: excess_same was kept (2026-08-21)

A/B cutting `_excess_same_penalty`, n=100, 0 truncated. **Cutting it leaned toward worse.**

| Metric | A (with) | B (cut) | Δ | t | 95% CI |
|---|---|---|---|---|---|
| score | 2329.90 | 2281.26 | −2.1% | −0.84 | [−164.0, +66.7] |
| merges | 214.4 | 209.7 | −2.2% | −0.97 | |
| cascades | 21.83 | 21.41 | −1.9% | −0.71 | |

win/loss 43/55/tie 2, paired difference −48.6 (SD of the difference=581.2). **Not significant** (CI crosses 0), but
unlike bumpiness (+1.5%, a 52/48 coin toss) every sign is negative. → **Keep it**.

**Lesson**: in [the sub-term table](#split-composite-terms-into-sub-terms-2026-08-21) the median candidate range was 0.00, so
it was read as "constant offset = dead", but **the median makes you misread "rare" as "powerless"**.
It moves in 39.4% of positions, and when it moves the weight is 20.0. The same shape, the corner pocket of `big_layout`
(19.8% nonzero, mean 24 points), had been rated "working", so the judgments were inconsistent.
**Look at the nonzero rate together with the size when it moves.**

Redrawn at n=300: **−2.2% (t=−1.60, win/loss 139/155)**. Not significant, but
it matches n=100's −2.1% in sign and size, with merges −2.0 / cascades −2.2 / steps −1.7 /
max_type −0.6%, every metric in the same direction. **The decision to keep it stands.**

### Measured: one night of A/B runs (2026-08-21)

Five terms were cut and measured in turn. **Not one deserved retirement.**

**This is five terms, not every term (corrected 2026-09-20).** The table below is the whole list, and it was
read for years as "every term has been cut", which is what kept
[cutting `foreign_aim`](#measured-the-foreign_aim-threshold-and-its-removal-2026-09-20) off the table although
that term escapes the two-ply band 32.1% when cut, three times anything else. `bury`, `bury_lone`, `perch`,
`pit`, `merge_big_side` and `corner_pocket` have never been cut either.

| Variant | What it did | n | score | t | Verdict |
|---|---|---|---|---|---|
| `so_pair_off` | cut left-right size inversions | 50 | **−7.0%** | −1.61 | **keep** (cascades −11.3%, early_crown −4.7%, both CIs do not cross 0) |
| `excess_same_off` | cut 3+ of the same type | 300 | −2.2% | −1.60 | **keep** |
| `valley_grow_off` | cut the valley-growing bonus | 300 | −1.7% | −1.12 | **keep** (cascades −2.8%) |
| `center_off` | cut the center tie-break | 50 | −2.6% | −0.66 | **keep** |
| `so_ideal_off` | cut the assigned-seat deviation | 300 | +0.2% | 0.13 | **keep** (→[Terms divided by an average](#terms-divided-by-an-average-thin-out-as-the-board-fills-2026-08-21)) |
| `same_type_pull_x5` | **new**. penalize same-type scatter at 0.1/px | 50 | −2.9% | −0.75 | **not added** |

**The band escape prediction held.** In screening on 450 positions only
`so_pair` 7.3% and `center` 8.9% passed the threshold, and the only one that actually moved a lot was `so_pair` (−7.0%).
The rest were 0.0-1.8% and every A/B was null. **Looking at band escape before the A/B tells you which will move.**

**But band escape only looks at the late game** (`--skip 60`). Terms that work early do not show up here
(`so_ideal` is one).

The methodology measured the same night is in
[Pairing barely helps](#how-to-measure-traps-we-keep-stepping-in) (reusing side A).

### Retired: big fruits not close enough (2026-08-21)

A/B cutting the second half of `_big_layout_penalty` (a continuous quantity penalizing gaps between big fruits),
n=100, 0 truncated. score 2335.57 → 2404.60 (+3.0%, t=1.10, CI [−55.5, +193.5]),
merges +2.9%, cascades +2.0%, win/loss 52/48. **Not significant, but the signs line up on
the "better cut" side**, consistent with its mechanism of a |value| mean of 0.14 points → deleted.

It was a term eaten by its own exemption clause. Big fruits usually line up in size order, so between adjacent pairs
there is exactly a "missing type", and exempting that diameter makes the gap vanish.
**Nonzero for only 16% of candidates, and 0.14 points when it moves** (→[sub-terms](#split-composite-terms-into-sub-terms-2026-08-21)).

The remaining corner pocket part was renamed `_corner_pocket_penalty`. **Putting two rules of different nature under one name
buries one part's work in the other's noise and gets misread** — both this section and
[excess_same](#measured-excess_same-was-kept-2026-08-21) are examples.
`BIG_CLUSTER_SPAN` was only used by not-close-enough, so it went too.

**Note**: measurements of `big_layout` appearing earlier in NOTES (5.7% outside the band and so on) are
**from when the 2 rules were combined**. They are kept as the record of that time.

### Retired: bumpiness (height variance) (2026-08-21)

An A/B cutting `_height_variance` (spread of crowns per column bin) at n=100, 0 truncated, is
null. score 2312.42 → 2346.60, t=0.53, CI [−94.5, +162.8], win/loss 52/48, and
the sign if anything favors cutting it. **The idea of "penalizing bumpiness" was measured and dropped.**
The reason is that it is continuous — it only swaps candidates inside the band and cannot push them out
(→[Split composite terms into sub-terms](#split-composite-terms-into-sub-terms-2026-08-21)).
`DANGER_Y` and `_top_crown` were only used for relaxing it, so they went too. Tie ranking is
carried explicitly by `center_tiebreak`. Details in `git log -- src/penalties.py`.

### Replaced the dangerous height slope with a filter (2026-08-20)

The slope `(DANGER_Y - crown) x DANGER_CROWN_WEIGHT` was replaced by the lethal-move filter in `choose_x`:
if any candidate survives, lethal ones are dropped before eval is compared. Both behaviours are pinned in
`tests/test_policy.py` (the self-destructing board is move 172 of seed=982108, the stuck one move 214 of
seed=221700).

- **A capped penalty cannot outweigh eval, a filter can.** The slope was at most 28.0 even at the death line,
  while the eval gaps that chose lethal moves ran 8.5 to **261.3** (`bury`, `excess_same`, `size_order`, not
  merge points). It only ever worked as a tie-break: cutting it flipped 5 positions that tied at 0.00
- **In 6 games the filter removed every avoidable death.** On the slope, all 6 deaths had a surviving move
  available; with the filter the only deaths left are stuck boards where every candidate is lethal
- **Score was never measured** (band escape of the slope alone was 4.7%, inside the null zone)
- **No term looks at absolute height any more.** The only deterrent is "does the next move die", which sees two
  plies. Whether that walks the board into stuck positions by itself is still the open question

### Vertical size order, stage gate, trapped-fruit penalty (2026-08-18, reverted)

Three rules built after a peach-orange-peach collapse, all reverted: at n=25 they read -8.5% / -6.0% / -4.1%
(-5.5% together), none significant but **every metric of all four runs negative**, and the worsened seeds all
went max_type 10 -> 9. What is worth keeping is why they were wrong in the first place:

- **The collapse was 13 moves older than the symptom.** At move 25 a trapping move beat 13 non-trapping ones by
  0.07 on a plateau 0.09 wide; by move 28 every placement was already bad. peach-orange-peach was the result
- **The stage gate is logically unsound.** A valley *is* "squeezed by fruits bigger than itself", so a valley
  always implies an inversion (true on all 332 boards measured). Gating recovery on the inversion rate is a
  no-op at 0 and only forbids recovery above it
- **A big fruit on small ones may be the normal state of this game**, because merging creates the big fruit
  right where the small ones were. The horizontal rule was traced to a real collapse; the vertical one was made
  by analogy alone
- **The trapped-fruit penalty fixed the move it was written for and still lost 4.1%**, the first of the three
  times a home-made structural metric pointed the wrong way (→[How to measure](#how-to-measure-traps-we-keep-stepping-in))

### Deciding perch acceptance by "orange or bigger" (2026-08-20, rejected)

Replacing `_perch_penalty`'s criterion (type gap to the biggest fruit, `PERCH_MIN_GAP` 5) with an absolute one
("orange or bigger may sit on top"). Rejected at n=10: every metric negative and **max_type -6.5% (t=-2.71,
CI [-1.1, -0.1])**, with four seeds dropping a tier.

- **It locks mid-size fruits out of every big fruit's shoulder**, which is also where the next rung gets built,
  so the ladder stops growing; and it loosens the other way at type gap 5 (an orange on a melon's shoulder).
  It lost on the tightening and the loosening side at once
- **Still open: the symptom it was written for.** At move 34 of seed=956317 a dekopon on a peach's shoulder ate
  the orange on the ladder's bottom rung at move 40. The shoulder was not the cause, so a term for this has to
  look at **"a merge that eats the bottom rung of a ladder"**, not at sitting on a shoulder

### Retired: `packed_small_side_penalty` (2026-08-19)

The only penalty that fired on pre-drop geometry alone: a fixed 8.0 on small-side candidates when the floor was
packed (`_floor_packed`, `_small_side_room_ok`). Adopted at n=100 on a **non-significant** point estimate
(+46.9, t=0.85, CI [-62.3, +156.1]) and deleted later on per-position evidence (125 positions, 5 seeds):

- **It never applied to the chosen move** (0/125) and only ever excluded candidates; removing it changed 4.8% of
  moves
- **40% of the candidates it penalized had a better post-drop board than the move actually chosen** (75/189),
  so it pointed the opposite way from `board_penalties`
- **A fixed 8.0 overrode a correct continuous term.** At move 52 of seed 642746 `size_order` was rightly charging
  6.159 more for the blunder; packed's 8.0 flipped it, and an orange of diameter 77.1 was jammed into a 28.9 gap,
  knocking the pineapple 102.6 from the corner to the center
- **No A/B was run for the deletion**, which overturned an adoption decision. Rechecking by score has not been done

### `bury_block` was retired (2026-08-18)

`bury_block_penalty` was deleted because **no effect could be detected with either structural metric**.
Structurally, `14.0 × (drop_type - under.type)` is itself the type-gap penalty for "a big fruit on top of a small one",
with just a "the fruit below has a partner" condition and a 9x weight attached.

On 166 positions, removing it changes 10% of moves. Even so, board dirt (horizontal + vertical inversions) is +40 current /
+40 retired, exactly 0 net, and **even for its real job of protecting merge pairs, removing it leaves slightly
more** (−2 → ±0). The merge counts are identical.

Measured at n=25 (seed=221700) with A=master / B=retired, score 1978.60 → 2014.88 (+1.8%,
t=0.35), steps +1.3%, merges +1.8%, cascades +2.4%, max_type ±0. win 13 / loss 12.
No significant difference, but **not one metric leaned negative**. This is **not evidence of improvement but
confirmation of no harm**. It is enough basis for removing one rule.

**Note**: at the time it was measured with vertical size order and the gate in place, which were later reverted,
so **this retirement alone remains unmeasured**.

### Ideas that did not work (dropped at screening)

- **"Penalize when the biggest fruit on the big-side wall is lifted off the floor"** (`_corner_lift_penalty`, w=20.
  Aimed at fixing [move 40 of 803005](#example-move-40-of-803005-on-a-merge-move-the-layout-does-not-enter-eval)):
  **0.0% escape the band** (489 positions, 6 seeds × 240 moves, `--skip 60`). Not even a move changes,
  0/489. The cause is the constant value: **only 1.8% of positions have candidate range > 0, and in 21.5% of positions
  every candidate gets the same 20.0** (compare: `pit` 97.1%, `size_order` 99.8%, `corner_pocket` 11.5%).
  Once the big fruit is lifted, there is no candidate that puts it back on the floor that move. Raising the weight hits a ceiling:
  0.4% at effective w=100, **0.6% even at w=800** (of the 9 positions where a range appears, only 3 can be moved).
  The implementation is reverted. **The hole of `_corner_pocket_penalty` looking only outside remains**
- **`size_order_pair_weight` from 1.5 → 9.0**: agreement 88.6%, and the inversion increase of changed moves is **+0.11**.
  It is a global statistic, the pair count of the whole board, so dropping one fruit is buried in the baseline. **This line is dead**
- In contrast, a local term counting per move "the inversions the dropped fruit itself creates" has agreement 80.7% at w=1.0,
  and changed moves average **−4.00 pairs**. The difference was local versus global
- **Running BC on only the top teacher data**: won't do. It cannot even fit the unfiltered teacher
  (→[BC does not reach 60-70% match](#investigated-bc-does-not-reach-60-70-match-2026-08-05)),
  and **`choose_x` is deterministic, so the spread of score between seeds is 100% draw-order luck**
  (n=24, mean 2012, SD 332). Picking the top means learning "how it played when lucky".
  If done at all the order is reversed: first make `src/training/encode.py` candidate-conditioned
- **Widening bury's vertical window to the partner's diameter** (`0.6r` → `2r`): **6.1%** escape the band,
  in the null zone. Per position, agreement is 89.9%, and in the 24 changed cases the intended misses halve but
  **ordinary burying increases** (the band escape of `bury` itself drops from 20.6% → 14.7% = it just took over
  the work). **And after calibration the premise disappeared**: the fraction of fossils under a touching roof went
  from 21% → 46.6%, so the current window already sees them. *Measured before calibration*
- **Measuring big-fruit proximity by center distance instead of x gap**: the cluster term reads vertically stacked pairs as
  "gap 0" (17% of same-type big-fruit pairs are this shape). Fixing it gives 5x the value late in the game, but **it changes 16.0% of moves
  and escapes the band 1.4%**, and 0.0% when the weight is tuned. The same shape as `big_layout` itself:
  **as long as it is continuous it only swaps inside the band**. To make it work, it has to be not a distance but
  a binary condition "does this move split a big-fruit pair". *Measured before calibration*

## Investigated: sudden death from scattered low-tier fruits late in the game

**Diagnosing the cause of death**: every episode ends in `dead` and never reaches the `max_steps` cap.
Replaying one episode move by move (seed=20260816), for 10+ moves before death
low-tier fruits such as 5-8 cherries, 3 grapes and 4 dekopons remained scattered and unmerged.
The final move had no safe landing and died instantly. In the position just before it, dropping a cherry anywhere from x=0-400
produces no merge at all. So it is not a problem with "that move": much earlier,
low-tier fruits were squeezed from the sides by big fruits of other types and **scattered into physically unmergeable positions**,
which is the root cause.

**Improvement attempts (none confirmed; code reverted)**

| Attempt | Content | Result |
|---|---|---|
| triangular excess-same | `_excess_same_penalty` from linear to triangular | splits: +1.9% at n=24 / -3.0% at n=40 |
| side isolation penalty | detect moves that block both sides of a partnerless fruit | -9.2% at n=32 (difference 195 against SE~206) |
| three-ply lookahead | expand the third move for only the top 2 by eval. 313→401ms per move | -0.7% at n=32 |

### Investigated: the bonus side of eval is not the bottleneck (2026-08-17)

**Hypothesis (wrong)**: since the bonus is the real game's score itself, a cherry merge is worth only 1 point, while
the penalties are on the order of `EXCESS_SAME` 20 and `FOREIGN_AIM` 100. So perhaps the motive to clean up small fruits is
structurally buried.

**What was tried**: `FRAGMENT_WEIGHT`, penalizing the number of fruits on the board itself. One merge lowers the count
by 1, so it is mathematically the same shape as "a merge bonus independent of type".

**It failed before reaching an A/B.** In agreement screening (180 positions) the fraction choosing the same x as current is
**98.9-98.3% at w=3-15, and still 94.4% at w=25**.

**Why it does not work** (270 moves recounted): moves that merged 138 (51%), **moves that passed up
an available merging x 6 (2%)**, moves with no merge available anywhere 126 (47%).
**In 96% of positions where a merge is possible, the current policy already takes it.** Even with a 1-point bonus, merging
removes a fruit and lifts the bury, excess-same and height penalties wholesale, so
**lifting penalties was standing in for the bonus**.

**The view of the cause of death is updated too.** Measured by game progress (3 games, 575 moves), the fraction of "moves that can merge" is
47% early → 57% late, and **does not fall late**. Meanwhile the fruit count keeps rising, 4.3 → 17.0.
The late collapse is not "**it can no longer merge**" but "**merging cannot keep up with supply**".
Each move always adds one fruit, while a single merge removes only one; only cascades remove several.
This is also consistent with `cascades` consistently being the sharpest proxy metric.

## Material arithmetic (distance to a double watermelon)

Spawns are uniform over type0-4, so 6.2 cherry units per move. One watermelon = 1024 units,
a double watermelon = 2048 units. Measured (average of 6 games): 1217 units on the board at 192 moves, 59% of what is needed.

But **by area there is enough**. The area needed to hold the same 1024 units is 39k for one watermelon,
57k for two melons, 299k for 64 oranges, 651k for 1024 cherries (**17x less when consolidated**).
The board holds 135k measured at death, so holding 2048 units as two watermelons (79k)
physically fits. **What is missing is neither material nor moves, only consolidation.**

## When to move

- Do not decide x on a moving board. Waiting for it to settle takes priority over lookahead (`src/game/settle.py`)
- Wait for creep not only on instantaneous velocity but also on sideways drift while quiet

## Policy (bootstrap) design

**Priority**: not breaking the board ranks above score. The final goal is not mean score but
a double watermelon, firing on the big side after waiting to draw one orange or two dekopons
(the shape `src/ladder.py` only detects). When deciding penalty weights, first check that the accident-avoidance side
is not overriding size order and trapping. The basis is
[how the board collapses](#investigated-how-the-board-collapses-2026-08-18) and
[material arithmetic](#material-arithmetic-distance-to-a-double-watermelon).

- `src/policy.py` is a thin policy before RL. Only merging, dangerous height, burying, light size order and
  accident prevention for rolling / knock-aways
- The physics of falling, collision and merging is pymunk (`src/sim/sim_physics.py`; UT in `tests/sim/test_sim_physics.py`).
  `choose_x` scores with the same `simulate_drop`
- Moves are scored as `eval = score - penalties`. The only bonus is the real game's score; dangerous height, accidents and burying are penalties
- next lookahead: only the top `HELD_TOP` by held eval are re-evaluated with candidates at spacing `NEXT_CANDIDATE_STEP`
  (multiplied by `NEXT_DISCOUNT`). The physics is heavy, so it is coarser than held
- Burying is the main penalty. Moves that block a same-type pair waiting to merge with a bigger fruit of another type, directly above or on the shoulder, are heavily penalized
- Aiming at the center of a different type (`FOREIGN_AIM`): penalized if the fruit directly below is a different type and in its center band. OK if it is the same type.
  Not cut by `merges` (closes the loophole of rolling off a different type below and merging). Stacking a different type in valleys or on shoulders
  is not itself forbidden
- Excess same type (`EXCESS_SAME`): once 3 or more of a type accumulate, a penalty of 20 per excess fruit
- Valley growing (`valley_grow_bonus`): the valley fruit is the same type as held, or the valley fruit is one above held and
  held and next are the same type: a bonus for landing in that valley. The reference is the valley fruit; the wall types are not looked at
- Layout: big fruits stay close together. On the big side (`sign`), the corner pocket outside an edge-anchored L and below L's center
  is heavily penalized (`_big_layout_penalty`)
- But if a type is missing between two neighbors, that much gap is not closed. Closing it leaves
  no place for the missing type when it is drawn, and the only option is to send it outside and break the order
- Not included: push-in merges, restoring pushes, cascade gap opening, forced moves one tier up, hard-coded ladder firing
- Do not add UTs for concrete procedures. When something breaks, look at accident prevention or the observation side
- Held candidates are scored over the release error: the mean eval of x and x±`AIM_SPREAD`
  (→[Aim error costs a fifth of the score](#measured-aim-error-costs-a-fifth-of-the-score-2026-09-15))
- `CANDIDATE_STEP` stays at 12.0. Coarser puts the spot directly above a dangerous pile on the grid
  (`test_avoids_dangerous_tall_stack` failed at 20), and the finer side was measured down to 3.0 and
  reverted →[Candidate spacing and the merge window](#candidate-spacing-and-the-merge-window-2026-08-22).
  The per-move budget is put on the lookahead side (`HELD_TOP`)
- Cutting `SLEEP_FRAMES` does not work. A single `choose_x` gets faster, but the board settles differently and
  later moves get heavier, so the whole episode is actually slower (measured at 25). The physics fidelity
  (shared with `SimEnv`) also drops

### Current penalty rules

`eval = score (merge points) - penalties (penalties for accidents and bad moves)`. Per-move penalties are added in
`_evaluate_drop` (`src/policy.py`), board-wide penalties in `board_penalties`
(`src/penalties.py`).

**Per-move penalties (`_evaluate_drop`)**

| Rule | Function | Content | Weight |
|---|---|---|---|
| directly above a different type | `foreign_aim_penalty` | when the fruit directly below the drop column (center offset within ±20%) is a different type | `FOREIGN_AIM_WEIGHT` fixed 100.0 |
| valley-growing bonus | `valley_grow_bonus` | landing in a valley whose fruit is the same type as held / whose fruit is one above held with held and next the same type | `VALLEY_GROW_WEIGHT` **−3.0** (bonus) |
| merge pushed to the big side | `merge_big_side_bonus` | moves where the fruit made by the merge (held's lineage) stops **at least one radius of the dropped fruit** toward the big side of the drop column | `MERGE_BIG_SIDE_WEIGHT` **−0.5** (bonus) |
| center tie-break | `center_tiebreak` | distance between the drop column and the center. **A term only for ordering**, it does not express how good a move is | `CENTER_TIEBREAK_WEIGHT` 0.001 (max 0.19 < minimum merge score 1.0) |

**These two bonuses are mutually exclusive**. Valley growing applies only **when held itself did not merge**, and the big-side merge
only **when it merged** (`held_merged`, not the merge count `merges`, so that an unrelated merge elsewhere on the board
does not grant the exemption). The big-side weight of 0.5 is set as the cap that does not overturn the smallest
merge score difference of 1.0 (cherry→straw). The property that the ranking between merges is decided by
the real game's score is not broken.

**Board-wide penalties (`board_penalties`, on the post-drop board every time)**

| Rule | Function | Content | Weight |
|---|---|---|---|
| burying | `_bury_penalty` | how much merge-candidate fruits are covered by other types. The contact window is based on **both radii** `(under.radius + over.radius) × 0.9` (based on the lower fruit alone, the window narrows the more a big fruit sits on a small one and it escapes detection) | fruit with a partner on the board `BURY_WEIGHT` 20.0 / without `BURY_LONE_WEIGHT` 15.0 |
| perch | `_perch_penalty` | small fruits inside the footprint of a big fruit (from the biggest down to `PERCH_BIG_SPAN` 1 tier below) with their bottom above that big fruit's center. Counts the amount by which the type gap exceeds `PERCH_MIN_GAP` 5 (up to orange on a pineapple's shoulder is 0, dekopon 1 / grape 2 / strawberry 3 / cherry 4). Contact is not required, so shapes sitting on the pile with one tier in between are caught too. But if it fits **in a hollow whose type gap to the wall is `PERCH_RUNG_MAX_GAP` 1 or less**, it counts as the next rung and is exempt (`_is_rung`) | `PERCH_WEIGHT` 16.0x |
| pit | `_pit_penalty` | a fruit stuck in a valley of fruits `PIT_MIN_GAP` 2 or more tiers bigger than itself, **with no same-type partner in the same valley** (judged the same as `_size_order_exempt`). The walls are too high to merge sideways, and a partner can only come through the narrow gap directly above. A type gap of 1 tier is the next rung and not counted. Where `_perch_penalty` looks "above" a big fruit, this looks "between" | `PIT_WEIGHT` 8.0x |
| excess same type | `_excess_same_penalty` | 3 or more of the same type (up to 2 are allowed as waiting to merge) | 20.0 per excess fruit |
| size-order inversion | `_size_order_penalty` | pairs whose size order is inverted left to right (only fruits stuck in a valley of bigger fruits **and with a same-type partner left in the same valley** are exempt = `_size_order_exempt`. A partner outside the valley is blocked by the big wall fruits, so it does not exempt). **Valleys look at y**: a wall must overlap the fruit vertically and a partner must share both walls (`_valley_flanks`, `_has_partner_in_valley`). **Exempt on moves where held merged** (that hole is closed by `merge_big_side_bonus` above) | pair difference×**6.0** + ideal_x deviation×0.004 |
| corner pocket | `_corner_pocket_penalty` | the biggest fruit is on the big-side wall, yet there is a small fruit outside and below it (a fruit that gets behind L cannot meet its partner) | 50.0×(1+0.05×type gap)+depth×0.15 |

**Not a penalty: the lethal-move filter (`choose_x`)**

Candidates whose post-drop board crosses the losing line (`GAME_OVER_Y` 14.9) are discarded before comparing eval
as long as there is even one surviving candidate. It is not a penalty, so it is not in the table above
(→[Replaced the dangerous height slope with a filter](#replaced-the-dangerous-height-slope-with-a-filter-2026-08-20)).

Notes:
- The rules above have no ON/OFF toggles (the policy is not to keep toggles for permanent rules.
  The A/B procedure is in [CLAUDE.md](CLAUDE.md#when-touching-the-policy-or-training))
- Ladder detection (`src/ladder.py`) is currently unused by penalties (detection only)

### Run cost: faster physics and search width (2026-08-17)

The search cost is essentially the number of `simulate_drop` calls, so `HELD_TOP` / `NEXT_CANDIDATE_STEP` /
`CANDIDATE_STEP` / `LOOKAHEAD_FOLD_PX` decide the run time. Changes that make the physics or the search cheaper
without changing play are not A/B'd; they are checked like this:

- **How it was verified (for this kind of change, score is not measured)**: record the x / y of every fruit after each move
  with `repr()`, together with the chosen x, score and merge count, and **compare byte for byte** with the output of a master
  worktree. A few hundred moves over 3 seeds is enough: one substep of difference shifts a merge and every
  later trajectory changes, so it is a sensitive check
- **Where a drop's time goes** (cProfile, 2026-09-17, after the direct C calls `sim_physics._cp`):
  `cpSpaceStep` 44%, the quiet gate 21%, the merge scan 16%. The rest of the Python layer was already cut; what
  is left in Python is the gate and the scan. pymunk is pinned because the hot path reads its private internals
- **Memoizing `simulate_drop_held` saves only ~5%** (2026-09-23). A drop is a pure function of the board, the type
  and the column, so repeats are served from a memo: `SimEnv.step` replaying the chosen column, and the next
  lookahead on the chosen board asking for columns the following move's held candidates ask for again. Only
  5.6% of calls hit (1 seed × 60 moves), 739 → 702ms per move, byte-identical over 3 seeds × 100 moves.
  **Do not expect more from caching**: the next lookahead runs on 8 boards of which only one is played, and the
  held grid (12px) meets the next grid (16px) only every 48px
- **Python 3.14 alone is worth ~5%** (990 → 946ms, byte-identical, pytest and dxcam fine on 3.14), and ~23%
  together with the direct C calls. Not adopted yet: it needs the venv rebuilt, numpy 2.2 → 2.5 and the
  global ruff / basedpyright / vulture moved along

### Measured: where the frames of a drop go, and how alike the lookahead boards are (2026-09-23)

Two single-thread screens before choosing the next speed-up. 4 seeds (910000-3) × 150 moves = 600 positions,
159,377 physics runs. Per move the held ply makes 39 physics calls and the next lookahead 242 (**86% of the move**).

**Frames per drop**: mean 151, median 136, p90 240 (= `MAX_STEPS`, the 4 s cap).

- **12.8% of runs never settle and stop at `MAX_STEPS`; they hold 20.2% of all frames.** It is concentrated in the
  early game (~40% of runs over the first ~30 moves). Diagnosed on seed 910000 moves 3 / 8 / 15: a fruit lying on the
  flat floor keeps rolling at 5-35 px/s with angular speed above `SLEEP_ANG`. Chipmunk has no rolling resistance, so
  on a flat floor nothing takes the roll out, and the quiet gate never opens. The exported board then has that fruit
  mid-floor, and the next drop starts it again at rest. **This is a fidelity question as much as a cost one**: the
  real game's fruits do stop. Not touched (a physics change; it ripples into `SimEnv` and every measurement)
- **The final quiet window (`SLEEP_FRAMES` 45) is 25.9% of all frames** (32.5% of the frames of runs that settle).
  Inside that window the largest fruit drift is p50 0.13 px, p90 0.63 px (the gate caps it at `SLEEP_DRIFT` 1 px).
  Shortening it to 15 frames would drop at most ~17% of frames. Frames are not equal in cost (a fall with few
  contacts is cheaper than a settling pile), so both shares are upper bounds on time

**How alike the `HELD_TOP` boards are** (boards clustered in held-eval order when every same-type fruit matches
within the threshold, as `policy.board_shift` measures; each board then takes its cluster head's reply):

| threshold | distinct boards of 8 (mean) | next calls saved | whole move | move changes | escapes the two-ply band |
|---|---|---|---|---|---|
| 0.5 px | 4.21 | 47.9% | 41.3% | 2.8% | 11/600 |
| 1 px | 3.57 | 55.9% | 48.2% | 4.3% | 15/600 |
| 2 px | 3.08 | 62.0% | 53.5% | 5.5% | 19/600 |
| 5 px | 2.57 | 68.3% | 58.9% | 7.5% | 31/600 |

- Early boards are more distinct (4.7 at 1 px over moves 1-40, 3.0-3.2 afterwards)
- **Boards within 0.5 px can still get replies up to 39 apart** (p90 0.06, max 39.5). The reply is chaotic in
  sub-px differences of the board, so today's pick among near-identical boards is partly decided by physics jitter.
  "Escapes the band" above is measured against those jittered values, so it overstates what folding loses
- **Adopted: `policy.LOOKAHEAD_FOLD_PX` = 1.0.** On the same positions (seeds 642746 / 212721 × 120) a move takes
  **779 → 400 ms (0.51x)** with 229/240 moves unchanged. **A/B at n=50** (seeds 61073-61122, `--max-steps 400`):
  **null on every metric**, as a speed change should be. score 2600 → 2610 (+0.4%, t=0.10, 95% CI -7.1% to
  +7.9%), steps +0.1%, merges +0.3%, cascades -0.4%, max_type -0.4% (t=-0.42), early_score -0.2% (t=-0.83),
  win/loss 24/26; wall time 0.42x. **Read it as non-inferiority, not "no effect"**: the CI rules out a loss above
  ~7%, and ±100 points would need n≈181, which was not run. Thresholds above 1 px were not A/B'd.
  The committed constant plays byte-identically to the A/B's run-time variant (3 seeds × 150 moves)

### Adopted: widen the lookahead to 8/16 (2026-09-05)

`HELD_TOP` 2 → 8, `NEXT_CANDIDATE_STEP` 32 → 16. **224ms → 823ms per move (3.6x)**
(measured single-process on 2 seeds, 40 moves each after 40 warm-up moves).

**A/B** (`compare_policy.py`, `--max-steps 400`, random seeds, **0/500 truncated**).
n=150 and n=100 were run **twice on different seed bands** and pooled:

| Metric | A (2/32) | B (8/16) | Δ | t | 95% CI |
|---|---|---|---|---|---|
| score | 2327.43 | 2537.68 | **+9.0%** | 5.31 | [+132.3, +288.2] |
| steps | 235.8 | 252.2 | +7.0% | 5.06 | [+10.0, +22.8] |
| merges | 214.3 | 231.5 | +8.1% | 5.26 | [+10.8, +23.7] |
| cascades | 21.99 | 24.68 | +12.3% | 6.41 | [+1.9, +3.5] |
| max_type | 9.28 | 9.46 | +2.0% | 3.88 | [+0.1, +0.3] |
| max_wm | 0.32 | 0.48 | **+46.9%** | 3.46 | [+0.1, +0.2] |

win/loss 164/86. **Watermelons reached: 81/250 → 119/250.**
The two runs were score +10.5% (n=150, t=4.63) and **+6.8% (n=100, t=2.68)**, so
**the sign and significance reproduce on different seeds**. The point estimate is smaller in the second run

- **It is not just survival that grows.** Per move, score/move +2.0% (t=4.35),
  cascades/move +4.9% (t=3.66). The quantiles rise wholesale too, median 2237 → 2620
  (unlike the "lift the bottom, trim the top" shape of 2026-08-17)
- **It also reproduces 2026-08-17.** Then +3.8% with type10 reached +67%, now +9.0% with
  watermelons reached +47%. **The score point estimates differ, but the increase in watermelons reached is close.**
  The decision then was not refuted; **n was simply not enough**
- **What works is `HELD_TOP`.** Comparing chosen moves on 160 positions,
  2/16, with only `NEXT_CANDIDATE_STEP` at 16, **matches the old 2/32 97.5%**,
  doing almost nothing by itself. 8/32, with only `HELD_TOP` at 8,
  **matches 8/16 96.2%** at a cost of 3.6 → 2.6x. **8/16 is what went through the A/B, so
  that is what was added**, but if the cost becomes a problem 8/32 is the first thing to cut
  (whether the remaining 3.8% of moves are harmless is unmeasured. The difference between 8/16 and 2/32 also comes from 12.5% of moves)
- **Widening further is closed** →[Won't do: widen the search further](#wont-do-widen-the-search-further-168-and-beyond-2026-09-16)
- **The cost carries straight over to training.** Teacher collection (`train_sim.py` /
  `collect_value.py`) is also 3.6x. For collection alone, running with `HELD_TOP` lowered
  is a reasonable call
- **Why it works reinterprets the tie band.**
  [The inside of the band is indifferent](#settled-the-tie-band-really-is-indifferent-2026-08-19) is
  a measurement that **"randomly reordering the band as seen by the first-ply eval changes nothing"**, and
  does not mean "the candidates in the band are truly equivalent". With `HELD_TOP` at 2, of the candidates lined up in the band
  **only 2 went through the next lookahead**. Widening to 8 lets the band be ranked
  by the result of next. **The band cannot be split by the first-ply eval, but it can be split by a deeper search**
- **The n=8 preview came out with the opposite sign** (−10.5%). The SD of the difference is 626, so the SE at n=8 is 221.
  **Divide out the required n before running** (→[How to measure](#how-to-measure-traps-we-keep-stepping-in))

### Won't do: widen the search further (16/8 and beyond) (2026-09-16)

**Do not propose widening the search again.** The proposal keeps coming back from reading the 8/16 story above as
"a required n was written down and never run, so run it". **That precedent does not transfer.** 8/16 was shelved
before anything deeper had been measured; since then two measurements closed the road:

- [The third-ply expectation](#measured-and-dropped-third-ply-expectation-2026-09-11) was run and is **null**
  (n=50, score +0.1%, t=0.02), and **86% of the moves it changed were swaps inside the two-ply band**
- [The two-ply band mostly holds a single board](#measured-the-two-ply-band-mostly-holds-a-single-board-2026-09-13):
  70.9% of banded positions collapse to one board and **the merge outcome differs in 0.0%**

A wider search spends its extra candidates in that band, which is where nothing is left to order.

On 160 positions, moves of even wider settings were compared with 8/16:

| Setting | agreement with 8/16 | cost ratio per move |
|---|---|---|
| 12/16 | 98.8% | 1.6 |
| 8/8 | 98.1% | 1.6 |
| 16/16 | 97.5% | 2.0 |
| 16/8 | **95.0%** | **3.1** |

**The calibration point is the 8/16 A/B itself**: 8/16 agrees with the old 2/32 87.5% (12.5% of moves change for
+9.0%). Even the widest, 16/8, changes **only 5.0% of moves**, for a linearly scaled expectation of about +3.6%.
Just moving that difference's CI away from 0 needs n≈180, and with power taken into account n≈360. At 207s/game
for A and 663s/game for B that is **a 10-hour run**. The order of magnitude does not match the headroom.

- **That linear scaling is itself unreliable**, and it is the optimistic side of the estimate: the third-ply
  expectation changed 17.4% of moves for score ±0. Read the basis for not running 16/8 as "the changed moves stay
  inside the two-ply band", not as the change rate
- **The cheaper direction was already taken.** If search cost ever becomes the problem, 8/32 (`HELD_TOP` only)
  matches 8/16 on 96.2% of moves at 2.6x instead of 3.6x — that is a cut, not a widening

**What would reopen it**: a measurement that the moves 16/8 changes **leave the two-ply band** (eps 0.1, the way
`weight_escape.py` and `value_escape.py` cut it), on positions from the current policy. Not a fraction of moves
changed, and not a fresh power calculation on the numbers above. Bring that number, or leave this closed
([CLAUDE.md](CLAUDE.md#when-in-doubt-ask-before-touching-anything): overturning a settled decision needs evidence
and a confirmation first).

**The reopening number, measured on the folded policy (2026-09-23).** Folding made the lookahead run on 3.23 distinct
boards per move instead of 8, so `HELD_TOP` can be widened at the cost the policy paid before folding. The
`weight_escape.py` cache keeps every living held candidate's replies, so `HELD_TOP` is analytic from it (469
positions, seeds 910000-5, every third move, early game included, folded exactly as `choose_x` does). Widening
never changes the values of the top 8 (same prefix, same fold heads), so a changed pick is always a candidate
ranked 9th or lower whose two-ply value beats the old best; "wins by > eps" is that margin exceeding the band:

| `HELD_TOP` | lookaheads per move | moves change | **wins by > eps (0.1)** | median margin of the changed |
|---|---|---|---|---|
| 8 (committed) | 3.23 | - | - | - |
| 12 | 4.41 | 1.5% | 1.3% | 8.0 |
| 16 | 5.65 | 3.6% | **3.4%** | 13.1 |
| **24** | **8.22** | 5.1% | **4.9%** | **12.0** |
| all | 12.61 | 6.4% | 6.2% | 15.4 |

- **This is the criterion this section asked for, and it is met on the `HELD_TOP` axis.** 96% of the moves 24
  changes leave the two-ply band, by a median of 12 eval points -- more than one bury. The third ply was the
  opposite shape (86% of its changes were swaps inside the band)
- **24 costs what the policy cost before folding** (8.22 lookaheads against the 8 of the adopted 8/16), so it is
  a reinvestment of the folding saving, not a new expense
- **The expected size is still small.** Scaled linearly from the 8/16 calibration (12.5% changed for +9%), 5.1%
  changed reads about +3.7%, which n=100 cannot resolve (it sees about +-5%); a clean read needs n of order 300.
- **Decided against by the user (2026-09-24): the expected gain is too small for the cost.** An n=300 A/B at a
  move cost 2.3x the current one is a whole night for about +3-4%. The number above stays so the question is not
  re-measured; the section stays closed. Reopen only with a reason the expected size is larger than this
- The next-candidate spacing (the "8" of 16/8) is not in the cache and was not measured here

### Measured and dropped: third-ply expectation (2026-09-11)

The top K by two-ply value (held eval + `NEXT_DISCOUNT` × best next) were reordered including the expectation
of the best eval on the **third move** (after next; the unknown draw is taken as uniform over spawn 0-4).
Third-move candidates are spacing 32 + nearby fruits, dying candidates are excluded if living ones exist,
and 1000 is subtracted for types where every candidate dies. The discount is a further 0.55 on top of next.

442 positions (seeds 910000-5 played through on HEAD, every third move, early game included):

| K | moves change | out of the two-ply band (eps 0.1) | cost ratio per move |
|---|---|---|---|
| 2 | 12.2% | 1.1% | 1.75 |
| 4 | 17.4% | 2.5% | 2.5 |
| 8 | 21.9% | 4.5% | 4.0 |

**The A/B is null** (K=4, n=50, `compare_b_only`, 0 truncated):

| Metric | A | B | Δ | t |
|---|---|---|---|---|
| score | 2383.12 | 2385.10 | +0.1% | 0.02 |
| steps | 238.1 | 238.9 | +0.4% | 0.11 |
| cascades | 23.62 | 23.94 | +1.4% | 0.31 |
| max_type | 9.28 | 9.30 | +0.2% | 0.18 |
| early_crown | 350.1 | 347.9 | −0.6% | −1.38 |

win/loss 22/27/tie 1, score CI [−180.0, +184.0]. The signs do not line up, so n is not increased.
B side alone took 94 minutes on 16 workers.

- **86% of the changed moves were swaps inside the two-ply band.** Candidates within 0.1 on the two-ply value
  number a median 4 of the top 8 held, and the third move only reorders those.
  The same shape as [the first-ply band is indifferent](#settled-the-tie-band-really-is-indifferent-2026-08-19) appears at two plies
- **8/16 worked because it applied the known next to more candidates.** The third draw is unknown,
  and averaged over the expectation of 5 types no difference big enough to split the band remains
- **Screen search changes on "does it leave the two-ply band" too.** Not the move change rate.
  `band_escape.py`, which looks at the first-ply band, does not see the band of the current policy that ranks by two plies.
  But it is a necessary condition: `crown_danger`, which left the two-ply band 12.4%, was also null at n=250
  (→[continuous corner and height terms](#measured-and-dropped-continuous-corner-and-height-terms-2026-09-05))
- **The baseline for the 8/16 policy was `artifacts/baseline_816_n250.json`** (stale since [y-aware valleys](#adopted-y-aware-valleys--size_order_pair_weight-60-2026-09-14)). The B side of the 8/16 adoption A/B,
  250 episodes (seeds 322399-322498 / 368518-368667, cap 400), set as side A.
  4 seeds were run on HEAD and steps / score / merges / cascades / max_type matched.
  It can be passed straight to `compare_b_only.py --baseline` (discard it when the policy changes)
- The implementation is reverted. On the same position set `NEXT_DISCOUNT` 0.3 / 1.0 were also measured, leaving the two-ply band
  2.5% / 2.7% (moves changed 4.5% / 5.7%), and were not put through an A/B. Excluding candidates that die on the next move
  from next's best changes only 0.2% of moves

## Training

- **score / penalties**: `score` is the real game's merge score (1-65, no penalties), `penalties` are the penalties for accidents and bad moves.
  `eval = score - penalties` is **only for bootstrap move selection** (`choose_x`). The student's quality, saving and
  logs use the real game's `score` (moves on ties). **The RL reward is score too** (dense penalties are not rewards)
- `src/reward.py`: `merge_score(merge_types)` gives only merge points identical to the real game (cherry→0 …
  watermelon 55, double clear 65). No survival bonus or death penalty
- `src/training/encode.py`: fixed-length observation vector (the board **before the drop**; for BC)
- `src/training/features.py`: features of the board **after the drop** (for the value function; one column per term)
- Collecting value data: `python scripts/collect_value.py --episodes 20`
  (post-drop board -> points actually scored afterwards. The candidate table is also kept every `--candidate-stride` moves)
- Fitting and screening the value: `python scripts/train_value.py`
  (`--sweep` for the signal per horizon, `--carry` for whether it carries across games)
- `src/sim/sim_env.py`: headless drop sim. `SimStep` is the real game's `score` only
- Evaluation: `python scripts/eval_policy.py` (`--policy bootstrap|learned`. `--workers` default = logical cores/2)
- A/B: `python scripts/compare_policy.py`. **Plug the change you want to compare into `_apply_variant`**
  (empty makes A and B identical, and a warning that every seed tied appears). A warning appears if even one `max_steps`
  truncation occurs. Omitting `--seed` makes it random. `--out` saves raw data as JSON
- Searching for proxy metrics: `python scripts/analyze_ab.py <dump.json>`
- Screening: `python scripts/band_escape.py` (→[Screen on "does it escape the band"](#screen-on-does-it-escape-the-band))
- Statistics are in `src/util/stats.py` (paired t / 95% CI / required n / correlation). scipy is not installed
- Training: `python scripts/train_sim.py` (collect → offline BC. The default max-steps=300 is a cap,
  not the losing line). best is score → moves → match
- Teacher collection runs in parallel with `ProcessPool` (default workers=logical cores/2; 8 on a 9700X; `--workers 1` for serial)
- `src/training/agent.py`: MLP with 32 discrete column bins / hidden 128
- Live play: `python main.py` (defaults to learned if an npz exists. `L` toggles bootstrap, `--policy bootstrap`)

### Investigated: BC does not reach 60-70% match (2026-08-05)

Measuring the existing checkpoints, score was only about half of bootstrap (~2000-2150)
(~1040-1060), far from the condition for starting RL.

**Bug found (fixed)**: `MAX_FRUITS` in `src/training/encode.py` was 16, packing the board's fruits
starting from the biggest types and cutting off the rest. Late in the game boards with over 20 fruits are common
(23 measured), and the first to be cut were cherry/strawberry —
the very culprits of the accident identified in [sudden death from scattered low tiers late](#investigated-sudden-death-from-scattered-low-tier-fruits-late-in-the-game)
were invisible to the student. Raised to 32 so effectively nothing is cut.

**It still did not solve it**: with the teacher data fixed (150 ep, n=32562),
an exhaustive sweep of lr 0.05-1.0 × epoch 80-300 × hidden 128/256 did not reach match 30%
(best: 29.1% with hard label, lr=0.5, hidden=256, epoch=300), and score plateaued at 900-1150.
The soft label approach was actually lower (15-21%).

**What we learned**: bootstrap is a policy that actually runs `simulate_drop` per candidate and compares the results,
and a 1-hidden-layer MLP imitating that judgment from only the static features of `encode.py` (a list of fruit type/x/y/r)
plateaued whichever of learning rate, epochs and soft/hard was tuned.
**It will not get there unless the capacity or the feature design itself (including per-candidate landing results in the features) changes.**

**Accounting for the tie band is not enough either (2026-08-19)**: since the teacher chooses randomly inside the band,
`match` measured by exact agreement drops regardless of the student's capacity. Remeasured by band agreement (band eps=0.1,
32 action bins, **with a random-shot control**), overall 10.1% → **33.6%**. But on ground where the control is 19.8%,
it is **only 1.7x**. And the ratio to control goes from 2.4x early → **1.4x late**:
**in the stretch where the board is decided, the student is nearly random**. The gate's scale was indeed too strict, but
it is not at the level of "able to imitate the teacher".
(Caveat: the checkpoint used is hidden=128, not the best of the sweep)

### Measured: ranking candidates by their own post-drop features breaks the BC ceiling (2026-09-16)

[BC does not reach 60-70% match](#investigated-bc-does-not-reach-60-70-match-2026-08-05) ends with
"it will not get there unless the capacity or the feature design itself (including per-candidate landing results
in the features) changes". That was never tried. The rows for it already existed: `collect_value.py` keeps a
candidate table, and `artifacts/value_100ep.npz` holds **130236 candidate rows over 3096 positions** with the
19 post-drop features of `src/training/features.py` per candidate, the teacher's eval, and which one it chose.

Fit: ridge on the features **centred within each position** (the board-level offset is not what orders a
position), target the teacher's eval, 80/20 split **by position**, lambda 0.1-100 all within 0.5 points.
Scored by whether the ranker's top pick lands in the teacher's band (eps 0.1), against a random-candidate
control on the same positions.

| Phase | in the teacher's band | random control | ratio |
|---|---|---|---|
| early (move < 60) | 40.3% | 14.1% | 2.9x |
| mid (60-150) | 59.4% | 16.1% | 3.7x |
| **late (>= 150)** | **61.8%** | 14.2% | **4.4x** |
| all | 55.8-57.3% | ~15% | ~3.7x |

- **The phase profile is inverted against the old student.** Band agreement there was 33.6% overall against a
  19.8% control (**1.7x**), falling to **1.4x late** -- "in the stretch where the board is decided, the student
  is nearly random". Here late is the *strongest* phase. The bottleneck was the feature design, not capacity
- **It is linear.** No MLP, no sweep of lr or epochs; 19 features and a closed-form ridge. The old sweep of
  lr 0.05-1.0 x epoch 80-300 x hidden 128/256 never passed 30% exact match
- **Top magnitudes**: `fruit_count`, `perch`, `excess_same`, `size_order_pair`, `mean_height`, all negative
- **This ranker is not a speedup.** Its features are post-drop, so it needs `simulate_drop` per candidate just
  as the teacher does. What it buys is a student that can actually imitate the teacher's ordering, which is the
  gate RL was waiting on (→[REINFORCE on the linear ranker](#measured-and-closed-reinforce-on-the-linear-ranker-2026-09-17))
- **The teacher in this data is stale**: `value_100ep.npz` was collected 2026-08-30, before
  [y-aware valleys + size order 6.0](#adopted-y-aware-valleys--size_order_pair_weight-60-2026-09-14). The
  conclusion is about feature design, so it should survive, but recollect before building on the numbers
- Not measured: what this scores in play, top-1 exact agreement beyond the 16.8% here (the band is the right
  target since the teacher picks randomly inside it), and whether a nonlinear head adds anything

**The ranker plays on its own at 77% of bootstrap and 11x faster (n=50, 2026-09-17).** Agreement is half the
RL gate; the other half is "the student's score close to bootstrap", which needs it to actually pick moves.
`scripts/eval_ranker.py` scores every candidate's post-drop board with the fitted weights and plays the best,
**with no next lookahead at all**. Teacher data recollected on the current policy
(`artifacts/value_0916_n100.npz`, 100 episodes, 25890 moves, **267268 candidate rows** at
`--candidate-stride 4`, score mean 2625.7, 0/100 truncated, 121 min at `--workers 8`), weights in
`artifacts/ranker_0916.npz`.

| | ranker | bootstrap | ratio |
|---|---|---|---|
| score | 2029.0 (median 1842) | 2626.3 (median 2742) | **77.3%** |
| steps | 204.1 | 258.7 | 78.9% |
| merges | 186.7 | 237.6 | 78.6% |
| max_type | 9.16 | 9.60 | |
| max_wm | 0.32 | 0.62 | |
| wall clock per game | **~58s** | ~660s | **11x faster** |

- **The old student was ~50% of bootstrap** (~1040-1060 against ~2000-2150) and needed the full board encoding.
  77% from a linear model over 19 post-drop features is the closest the BC line has come to the gate
- **The speed is not the point but it is real.** The ranker replaces the whole second ply, so it costs one
  `rank_candidates` per move. It is a one-ply policy that recovers three quarters of a two-ply teacher
- **Where it loses is the long game**: steps and merges fall by the same ~21% as score, and `max_wm` halves.
  It survives less long rather than playing worse per move
- The fit reproduces on the fresh data: band agreement 38.1% early / 59.3% mid / **62.0% late** against a
  ~15% random control, against 40.3 / 59.4 / 61.8 on the stale 2026-08-30 teacher

**What the student is missing is the second ply, not fidelity (n=50, 2026-09-17).** Training the ranker on
**which candidate the teacher chose** (a softmax over the candidates of one position) instead of regressing its
first-ply eval is the better fit -- the labels come from the two-ply search, so regressing the one-ply eval was
aiming at the wrong target:

| Fit | top1 | in teacher band | train time |
|---|---|---|---|
| ridge on eval | 16.2% | 55.1% | instant |
| **conditional logit, linear** | **20.0%** | **59.3%** | 3s |
| logit + MLP h=32 | 20.3% | 57.8% | 67s |
| logit + MLP h=64 | 20.8% | 57.1% | 123s |

**A nonlinear head raises top1 and lowers band agreement**, so capacity is still not the bottleneck.

**But the better fit does not play better.** Same 50 seeds, `eval_ranker.py`, all one-ply policies with no
lookahead at all:

| Policy | score | of bootstrap |
|---|---|---|
| bootstrap (two plies) | 2626.3 | 100% |
| ranker, logit fit | 2035.0 | 77.5% |
| ranker, ridge fit | 2029.0 | 77.3% |
| **teacher's own eval, one ply** (`--scorer oneply`) | **1951.2** | 74.3% |

- **+4.2 points of band agreement bought +6 points of score** (SE about 85). Agreement is not a proxy for score
  here, the same trap as the home-made structural metrics in
  [How to measure](#how-to-measure-traps-we-keep-stepping-in)
- **The second ply alone is worth +34.6%** (1951.2 -> 2626.3). The whole spread between every fit above is 84
  points against the lookahead's 675
- **The ranker beats the one-ply teacher by 4.3%**, so the static post-drop features do carry some of what the
  lookahead sees -- but only **12% of its value**
- **So a one-ply student is capped near 77%** however well it imitates. Closing the rest means giving it the
  search or letting RL find (→[closed](#measured-and-closed-reinforce-on-the-linear-ranker-2026-09-17)) what the search finds. Do not spend more on the fit

**Measured and dropped: the ranker as a leaf value in the two-ply search (2026-09-17).** If a one-ply student
is capped by the missing lookahead, the other direction is to keep the teacher's search and put the ranker at
the leaves -- it was trained on the two-ply choice, so it should carry lookahead information into the leaf.
`value_escape.py --model artifacts/ranker_as_value.npz` (the logit weights rewritten in `LinearValue` form),
434 positions:

| lambda | median range of lambda*V | moves change | escapes the two-ply band |
|---|---|---|---|
| 1.0 | 0.71 | 19.1% | **0.9%** |
| 3.0 | 2.12 | 34.1% | 2.5% |
| 10.0 | 7.06 | 48.8% | 7.8% |

- **Below the learned V that was already null.** That one escaped 18.9% and moved nothing at n=150
  (→[adding V to choose_x](#measured-adding-v-to-choose_x-does-not-move-score-n150-2026-09-12)). At lambda 10
  the ranker has swamped the teacher's eval entirely (range 7.06 against a band of 0.1) and still escapes less
- **The reason is the band, again**: the same 434 positions collapse to a single board 70.9% of the time
  (→[the two-ply band mostly holds a single board](#measured-the-two-ply-band-mostly-holds-a-single-board-2026-09-13)).
  A leaf score cannot order boards that are the same board
- Caveat: the cached boards are from 2026-09-13, before
  [y-aware valleys](#adopted-y-aware-valleys--size_order_pair_weight-60-2026-09-14). 0.9% is far enough below
  any useful threshold that a policy shift does not change the call, but rebuild the cache before reopening

### Measured and closed: REINFORCE on the linear ranker (2026-09-17)

**The first run made it worse (n=200 paired).** `scripts/train_rl.py`, 30
updates of 32 episodes, step 2% of |w| along the gradient, temp 1.0, reward = score, advantage = discounted
return-to-go (gamma 0.99) standardised over the batch. 149 min at `--workers 8`; the weights moved 16.3%
(cosine 0.9885). Greedy, both weight files on the same 200 fresh seeds (`eval_ranker.py --seed 960000 --out`):

| Metric | start (logit) | after RL | delta | t | 95% CI |
|---|---|---|---|---|---|
| score | 2160.8 | 2045.8 | **-5.3%** | **-2.68** | [-199.7, -30.5] |
| steps | 214.3 | 205.5 | -4.1% | -2.49 | [-15.9, -1.8] |
| merges | 196.8 | 187.8 | -4.5% | -2.50 | [-16.0, -1.9] |
| max_wm | 0.37 | 0.28 | -25.7% | -2.05 | |

win/loss 92/108. **Every metric is significantly worse.**

- **The n=50 read had the opposite sign.** On the first 50 seeds the same weights showed +4.3% with score,
  steps and merges all +4%, which looked like a consistent lean. n=200 on fresh seeds reversed it. Same trap as
  the 8/16 n=8 preview (→[How to measure](#how-to-measure-traps-we-keep-stepping-in)): a lean on every metric at
  n=50 is not evidence. The training-curve drift (+3% from the first ten updates to the last ten) was noise too
- **Closed: REINFORCE does not improve the linear ranker, even along a gradient that is consistent (2026-09-17).**
  How the gradient was measured matters, and two measurements recorded here earlier were wrong:
  - Resplitting ONE batch 200 ways and taking the median cosine reuses the same episodes in every split, so it
    measures how that batch fell. It read +0.377 at 32 a side; training at 64 a side then drew -0.33 / -0.22 /
    +0.35 / +0.01. `train_rl.py --check-gradient` now estimates |E g|^2 and tr Cov from every episode once and
    predicts the cosine between independent batches
  - **128 episodes are too few for that estimate.** Two dumps of that size swapped which baseline looked alive
    (gamma 0.99: batch s/n +0.00702 then +0.00054, per-move -0.00095 then +0.00673)

  1024 episodes at the starting weights (`--dump` per 128, pooled with `--sweep`), direction agreement between
  the mean gradients of two **disjoint** halves of 512:

  | gamma | baseline | pooled s/n per episode | parity split | files 0-3 vs 4-7 |
  |---|---|---|---|---|
  | 0.99 | batch | +0.00113 | **-0.247** | **+0.552** |
  | 0.99 | per move / SD | +0.00084 | +0.198 | +0.260 |
  | 0.99 | per move, mean only | +0.00188 | +0.297 | +0.456 |
  | 0.999 | per move / SD | +0.00084 | +0.509 | +0.377 |
  | 1.0 | batch | +0.00031 | -0.327 | +0.506 |
  | **1.0** | **per move / SD** | +0.00081 | **+0.526** | **+0.381** |

  (gamma 0.995 and the rest of 0.999 / 1.0 sit inside these ranges.) **Every batch-baseline row flips sign with
  how the episodes are split**: its direction is the move-number artefact of whichever half it is computed on.
  **Every per-move row agrees under both splits**, and no single episode carries more than 13% of the sum
- **A held-out rule written before the data picked the unstable row.** It chose on half A by s/n and required only
  that half B's signal be positive; gamma 0.99 batch passed (A +0.00373, B +0.00366) while the two halves' mean
  gradients point apart (cosine -0.247). **Hold out the direction, not the magnitude**
- **Stepping along the good gradient still does not help.** gamma 1.0, per-move baseline, one step from the start
  along the pooled 1024-episode gradient (`--step-along`, predicted cosine with the true gradient ~0.67), greedy
  on the same 200 seeds as the start (`eval_ranker.py --seed 960000`, start side reproduced on HEAD):

  | step (of \|w\|) | score | t | win/loss |
  |---|---|---|---|
  | 1% | -3.2% | -1.74 | 87/107 |
  | 2% | -2.0% | -0.99 | 85/115 |
  | 4% | -2.7% | -1.25 | 96/104 |

  No step size helps and none trends up. **Sampled play (temp 1.0, the objective REINFORCE optimises) is flat too**:
  4% step 2021.0 -> 2003.9 (-0.8%, t=-0.38, 200 paired seeds, `train_rl.py --eval-only --sampled-only
  --rows-out`), so this is not a greedy-versus-sampled mismatch. The per-episode s/n of ~0.0008 means the true
  expected gradient is tiny next to one game's noise: the direction is real, the improvement per step is below
  what 200 games can see, and big steps (the first run's 16%) cost 5%
- **Sampling is not free.** The same 200 seeds score 2160.8 greedy and 2021.0 sampled at temp 1.0 (-6.5%). The
  n=16 read of "2070 sampled against 2025.9 greedy" was noise
- **The first run moved nothing.** A raw lr of 0.05 against |grad| ~0.0035 moved |w|=10.6 by 0.0004 in five
  updates. The step is now a fraction of |w|; check that |w| moves before reading any score column
- Not adopted. `artifacts/ranker_rl.npz` is the worse weights, kept only for remeasuring

### Decided: learn value from realized returns, not the teacher's eval (2026-08-30)

An external point ("the teacher actually drops candidates and looks at the results, while the learner only sees
the board before the drop") was right, and its substance is the same as the 2026-08-05 conclusion above. The features were moved
to the post-drop board (`src/training/features.py` / `scripts/collect_value.py`).

**The label is the realized return. Do not regress the teacher's eval.** Merely approximating eval
hits the same ceiling as the teacher. The inside of the band was measured as truly indifferent at n=133
(→[Settled](#settled-the-tie-band-really-is-indifferent-2026-08-19)), so the only thing that can put an order into the band is
"how many points were actually scored from that board onward".

**The road of deepening the search to 2-4 moves is not taken.** It was part of the same point, but
the 08-17 run of width 8/16 ([Adopted](#adopted-widen-the-lookahead-to-816-2026-09-05)) showed +3.8%,
3.68x the cost, not significant at n=100, and
in [the lethal filter](#wont-do-deepen-the-lethal-filter-to-two-plies-2026-08-20) candidates split at two plies
in 0/10 cases for over 30x the search. **"The branching point is 3 or more moves earlier" was written
as a reason not to deepen**, not as grounds to deepen. It is easy to misread, so this note is added.

### Measured: V predicts the next 100 moves (n=100, 2026-08-30)

100 games, 24421 moves, 130236 candidate rows, ridge (`scripts/train_value.py`, closed form, numpy only).
**`--horizon 100 --detrend --drop-dead` is the best fit** (test R^2 0.151, r(V, move number) -0.153). Horizons of
1-10 moves carry signal that `choose_x` already sees through simulate and the next lookahead, and alpha from
1-10000 does not change the order. What is worth keeping is how to read a fit at all:

- **Detrend or the fit is "how many moves are left"** (without it, test R^2 0.688 at r(V, move number) -0.948).
  Only after subtracting the mean per move number does it measure "is this board good for this stage"
- **Do not screen on R^2.** It penalises scale mismatch, so a high-variance final return reads 0.013 while the
  ranking correlation is 0.286 +- 0.042. Only the ranking is used
- **A feature constant across the candidates of a position cannot rank them, however much fit it earns.**
  `units` is conserved by merges and is **exactly equal for every candidate** (100.0% measured), yet without
  detrend it takes the largest coefficient; `sign`, `watermelon_count`, `melon_count`, `max_type` are the same
  (→[Properties that cannot be changed](#do-not-penalize-board-properties-the-current-move-cannot-change-2026-08-21))
- **The tie rate alone does not measure traction.** `big_wall_gap` 0.4% and `big_floor_gap` 3.3% tie rarely but
  their median range is 0.001 (0.4-0.5px), which is physics jitter. **Always read the tie rate next to the range**

### Settled: how a game ends cannot be predicted; the cheap screens are exhausted (2026-08-30)

**Fix the move number and compare games with each other** (`--carry`). Pooling across positions inflates the correlation with
consecutive boards of the same game (pooled r=0.28 against r=0.09 at a fixed move number). The target is the real game's score.

| Horizon fitted | move 40 | move 60 | move 100 |
|---|---|---|---|
| score / 100 moves | +0.091 ± 0.141 | +0.086 ± 0.110 | +0.030 ± 0.170 |
| score / to the end | +0.063 ± 0.076 | +0.129 ± 0.083 | +0.094 ± 0.140 |
| cascades / 100 moves | +0.124 ± 0.128 | +0.109 ± 0.096 | −0.002 ± 0.131 |
| cascades / to the end | +0.069 ± 0.045 | **+0.141 ± 0.059** | +0.062 ± 0.129 |

**No row exceeds 0.15.** This is the same range as
[r = 0.00-0.12 recorded for the inversion rate](#how-to-measure-traps-we-keep-stepping-in),
values for which that metric was concluded "unusable as a per-episode metric". **"Boards that earn well over the next 100 moves"
can be predicted, but "games that end with a high score" cannot.**

- **Did not work: `cascades` as the label.** It is a proxy validated against score
  (sensitivity ratio 1.34-1.40), so it seemed easier to fit, but at the 100-move horizon after detrend it is
  **0.087 ± 0.110** (score is 0.167 ± 0.033), actually weaker. It happens in only 9.5% of 24421 moves,
  a sparse event, and counting noise wins in a 100-move window. **Low variance in an A/B and low variance as a training label
  are different things.** `merges` is kept in the collection, so no redraw is needed
- **A V that predicts its own horizon better does not necessarily carry across games.** The 100-move label has
  R² 0.167 on its own target yet 0.03-0.12 across games, while the "to the end" label has R² 0 on its own target yet
  is tightest across games. **Aiming at the target directly beats going through an easier proxy**
- Correlation is observation, not causation. A board with high V may be high not "because it is a good board" but "because that game
  happened to be going well". It cannot be separated for the same reason that
  [the value of a single move cannot be measured with rollouts](#how-to-measure-traps-we-keep-stepping-in)

The continuation (plugging into `choose_x` and the A/B) is below:
[Adding V to choose_x does not move score](#measured-adding-v-to-choose_x-does-not-move-score-n150-2026-09-12).

### Measured: adding V to choose_x does not move score (n=150, 2026-09-12)

With `policy.VALUE_MODEL` / `VALUE_WEIGHT`, λ·V (post-drop board) is added to the two-ply value (held eval + `NEXT_DISCOUNT` ×
best next) and the `HELD_TOP` candidates are reordered. V is
`--horizon 100 --detrend --drop-dead` fitted on `value_100ep.npz` (test R² 0.151).

**The screen is `scripts/value_escape.py`.** `band_escape.py`, which cuts the band on the first-ply eval,
cannot see the band of the current policy that ranks by two plies. On 434 positions (seeds 910000-5, every third move,
early game included), the two-ply band (eps=0.1) holds a median 4/8 candidates, and **all 8 are inside the band in 26.7% of positions**:

| λ | median range of λ×V | moves change | escapes the band | of which late (step≥60) |
|---|---|---|---|---|
| 0.03 | 0.15 | 16.8% | 2.5% | 0.0% |
| 0.1 | 0.49 | 31.6% | 5.5% | 1.6% |
| 0.3 | 1.46 | 44.5% | 11.5% | 3.8% |
| 1.0 | 4.87 | 58.5% | **18.9%** | 12.7% |
| 3.0 | 14.6 | 70.3% | 30.4% | 23.9% |
| ∞ | — | 81.1% | 44.0% | 40.4% |

**The fraction escaping the band caps at 44.0% even as λ→∞.** In 26.7% of positions every candidate is inside the band, so
no scoring function can escape. Escaping more in the early game (35.0% early / 12.7% late at λ=1.0) is
for the same reason as [terms divided by an average](#terms-divided-by-an-average-thin-out-as-the-board-fills-2026-08-21).

**The A/B is null** (λ=1.0, n=150, `compare_b_only`, side A = `artifacts/baseline_816_n250.json`,
0/150 truncated). Run **twice on different seed bands** and pooled:

| Metric | A | B | Δ | t | 95% CI |
|---|---|---|---|---|---|
| score | 2509.55 | 2496.82 | −0.5% | −0.25 | [−114.2, +88.7] |
| steps | 249.6 | 249.3 | −0.1% | −0.08 | |
| cascades | 24.36 | 23.83 | −2.2% | −0.91 | |
| max_type | 9.43 | 9.35 | −0.8% | −1.26 | |
| max_wm | 0.44 | 0.39 | −10.6% | −0.84 | |
| early_score | 247.33 | 238.48 | −3.6% | **−4.38** | [−12.8, −4.9] |
| early_crown | 350.0 | 345.3 | −1.3% | **−2.39** | [−8.6, −0.8] |

win/loss 77/73. **The n needed to speak to ±100 points is 152, so this n already resolves ±100 points
(≈4%). Every metric is on the negative side, so n is not increased** (→[How to measure](#how-to-measure-traps-we-keep-stepping-in)).

- **The first run at n=50 came out significant at +7.2%** (t=2.09, CI [+6.6, +336.7], win/loss 33/17,
  watermelons reached 14/50 → 26/50 at t=2.87). **On a different seed band at n=100 it was −4.1%** (t=−1.65,
  win/loss 44/56, max_type −2.2% significantly negative), the sign flipped, and pooled it is null as above.
  **Being significant once at the default n=50 is not enough to add it.**
  This is why [8/16 was run twice on different seeds](#adopted-widen-the-lookahead-to-816-2026-09-05)
- **Only `early_*` is significant.** That the variant fires is certain. r(score) is
  −0.03 / +0.03, so they are not proxies
- **The side A baseline is valid.** `compare_b_only` warns when the baseline commit and HEAD
  differ, but `git diff dcc3ecf3 master` touches only NOTES.md
  (zero code difference). In addition, with V off, 690 moves on seeds 910000-2 were
  compared byte for byte with master and matched

**Why it does not work. This is the real point.** Within the candidates, V moves only 5 continuous quantities.
The median contribution range within the top 8, and the fraction of moves that change when that term is zeroed:

| Feature | median contribution range | coefficient | moves change when zeroed |
|---|---|---|---|
| size_order_ideal | 0.472 | +6.2 | 11.1% |
| crown_margin | 0.245 | +45.2 | **22.1%** |
| mean_height | 0.171 | +36.5 | 11.3% |
| big_floor_gap | 0.080 | −27.1 | 17.1% |
| big_wall_gap | 0.033 | +24.2 | 10.6% |

**The remaining 10 have a median contribution range of 0.000.** `size_order_pair`,
−78.7, `excess_same` −48.7 and `max_type` +52.0, the large coefficients in the fit, **do not move even once among
the 8 candidates the policy chooses from** (→[Properties that cannot be changed](#do-not-penalize-board-properties-the-current-move-cannot-change-2026-08-21)).
`r(two-ply value, V)` within candidates has a median of −0.001 (50.0% negative); V is **orthogonal** to eval inside the band.

- **The order V puts into the band is nearly a linear combination of quantities already measured and dropped individually.**
  The continuous corner and height terms (`big_wall_gap` / `big_floor_gap` →[measured and dropped](#measured-and-dropped-continuous-corner-and-height-terms-2026-09-05)) and
  crown height (`crown_margin` / `mean_height`; `crown_danger` is null at n=250).
  **Combined linearly they split the band (18.9%) but score does not move.**
  "They cannot split the band alone, but a combination of weights should" is refuted here
- **A nonlinear model would not help.** It is not a capacity problem.
  The terms supporting the fit are **constants at decision time**, so a thicker model would only
  twist the same 5 continuous quantities again. **Fit (R², correlation) guarantees nothing
  about traction between candidates** — on the learning side too, [properties that cannot be changed](#do-not-penalize-board-properties-the-current-move-cannot-change-2026-08-21)
  apply as they are
- **Adding features that vary between candidates does not help either** — see the next section:
  most of the two-ply band is one board
- **The V fit and its collected data can stay as they are.** `value_100ep.npz` was collected **before** the 8/16 adoption
  (100 games with the 2/32 teacher), but as above the bottleneck is the features, so
  there is no reason to spend 3.6x recollecting
- **The plug-in point (`policy.VALUE_MODEL` / `VALUE_WEIGHT`) and `value_escape.py` were kept.**
  Disabled by default (`VALUE_WEIGHT = 0.0` computes no features), and play with it off was confirmed
  byte-identical to master. Removing it means that the next time features moving within candidates are added,
  the same plug-in point has to be rewritten and play invariance confirmed again from scratch

### Measured: the two-ply band mostly holds a single board (2026-09-13)

Before adding features, `scripts/value_escape.py` checked whether the candidates tied in the two-ply band
(eps 0.1) leave different boards at all. Same 434 positions (seeds 910000-5, every third move, early game included).
Two boards count as the same when every fruit matches by type within 2px; the biggest fruit moves 0.12px between
candidates at the median, which is physics jitter ([continuous corner and height terms](#measured-and-dropped-continuous-corner-and-height-terms-2026-09-05)).

| of the 351 positions with 2+ candidates in the band | |
|---|---|
| collapse to a single board | **70.9%** |
| hold 5 or more boards | 7.1% |
| the merge outcome differs | **0.0%** |
| max shift between boards that do differ, median | 15.6px |

Per feature, inside the band: every count feature splits in 0.0% of positions. The continuous ones
(`crown_margin` 72.1%, `size_order_ideal` 69.8%, `big_wall_gap` 49.9%, `big_floor_gap` 51.6%, `mean_height` 44.2%)
split by a median of about 0.0005 in normalized units, roughly 0.2px. Only `size_order_pair` (2.0%),
`corner_pocket` (10.3%) and `big_cornered` (1.1%) split by a real amount, and rarely.

- **In 7 of 10 positions there is nothing to order.** Any board score, learned or hand-written, can only
  pick among physically identical outcomes there. This bounds every "add a feature that varies between candidates"
  idea, which is why it was not built
- **Where boards do differ, it is one fruit placed about 15px elsewhere with the same merges.** Telling those apart
  would need to know how the next draws land, which is search, not a static board feature. The one change that ever
  moved score here was search ([8/16](#adopted-widen-the-lookahead-to-816-2026-09-05))
- **The learned value route is closed** for this policy. Reopen it only with something that changes which candidates
  reach the band, not how the band is ordered
