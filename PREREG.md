# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eighteen length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, three lengths, three teach-only runs in each cell, on the shared topic.

| | 10 minutes | 30 minutes | 60 minutes |
|---|---|---|---|
| `c1-skills` | 3 runs | 3 runs | 3 runs |
| `final` | 3 runs | 3 runs | 3 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 30 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 3
uv run p3 bench --config final --only teach --minutes 10 --repeats 3
uv run p3 bench --config final --only teach --minutes 30 --repeats 3
uv run p3 bench --config final --only teach --minutes 60 --repeats 3
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, three pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 30
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` matters at 30 minutes, where the ladder's full runs of `c1-skills` and `final` hold a 30-minute lesson too; it keeps them out, so every length is paired the same way.
These three sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

The single agent skills from c1-skills will produce shorter lessons as the time increases. I expect that the final will scale far better with the time allotted whereas the c1 version will be generally consistent across this difference. I expect that the final will be closer in all tests to a 1.0 length ratio.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what three runs per cell can show before you choose.
There are three blind teach pairs at each length, and even 3 of 3 for one config has a two-sided sign-test p-value of 0.25, so no single length can settle a preference on its own.
Across all three lengths there are nine pairs: 8 of 9 gives a p-value of about 0.04, and 7 of 9 about 0.18.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives three numbers per cell, and you can see a difference only when it is larger than the spread between the three runs.
So choose a Δ that is large enough to matter and large enough for three runs to see.

I will be measuring a delta that is the teach length ratio. I am expecting that the longer lessons should produce proportionally longer content. For this I will choose a delta of 0.1 for the ratio and as my delta.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the three runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

I will be measuring my subjective measure of the blind comparison against one another. Deciding on a preferred version against another. I will also assessing the lenth ratio as my primary metric as per my hypothesis. I will tally and use a ratio for the amount of cells that do not meet their target. Lastly, I will be using this cost against length measure where I will divide by the estimated minutes.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the three runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the three runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with three runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and three runs per cell.
Say which one worries you most for your hypothesis.

I will confirm this rule. The biggest worry considering my hypothesis is the rough length estimate. I worry that this might not be the best way to access how long a lesson would take, considering things like figures or varying topic difficulties.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

In my tests I saw the following data. In the 10 minute comparison, the c1-skill won 1-1-0. Also in 10 minute the c1 skill had a length ratio of 0.82 and the final had a length ratio of 1.18. The c1 took 1.5 minutes to generate while the final took 9.6, and the token difference was 369.9k against 2.88M. In this test there was no difference between these two almost exactly. Each was 0.18 off from the target of a 1.0 lengtho ratio but in different directions. Therefore the difference is exactly 0 against my delta of 0.1.

In the 60 minute test, each took a tally in the blind comparison. The length ratio for c1 was 0.57 and the final ratio was 0.69. C1 used 995.5k token and took 4.3 minutes while final used 4.66M tokens and took 15.6 minutes. In this case, c1's ratio was 0.43 off the target and final was 0.31 giving a difference of 0.12 which is greater than my delta. In this test, my hypothesis was supported. 

| | 10 min `c1-skills` | 10 min `final` | 60 min `c1-skills` | 60 min `final` |
|---|---:|---:|---:|---:|
| Blind picks won | 1 | 0 | 1 | 1 |
| Ties | 1 | | 0 | |
| Could you tell which was which | 0 of 2 | | 0 of 2 | |
| Facts present and correct (share) | 0.83 | 1.00 | 1.00 | 1.00 |
| Misconceptions asserted | 0 | 0 | 0 | 0 |
| Length ratio | 0.82 | 1.18 | 0.57 | 0.69 |
| Dead links | 0 | 0 | 0 | 0 |
| Tokens per scenario | 369.9k | 2.88M | 995.5k | 4.66M |
| Minutes per scenario | 1.5 | 9.6 | 4.3 | 15.6 |
| Subagents per scenario | 0 | 5 | 0.5 | 6 |

I would expand this to test across different topics and lengths. Overall, since my hypothesis was supported by one of tests I lean toward thinkingn that the final version is better are creating lessons at the target length. However, the C1 had a better score across the tallies, while being cheaper in terms of tokens and time. I think a reader should take away that the final version may be too slow for theh difference in quality, and might be overengineered.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.

I made some clarifications to my hypothesis on 12/2. I did not change what I was testing or my claim.
