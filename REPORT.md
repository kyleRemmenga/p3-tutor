# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-03 01:30 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.63 (0.59-0.70) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.33-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.64 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 0.69 | 0 | 0.80 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 1.00 | 0 | 1.01 | 0 | 0.80 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 1.00 | 0 | 0.85 (0.83-0.88) | 0 | 1.00 | 0 | 0 | 0.96 (0.92-1.00) | 0.00 | 0.20 (0.00-0.40) | 0 | 0.50 (0.33-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 478.5k (353.7k-570.6k) | 23.2k (21.3k-25.6k) | 2.7 (2.6-2.9) | 0.3 (0-1) | 0.50 (0.48-0.51) |
| `c1-skills` | 1 | 487.4k | 26.1k | 2.6 | 0 | 0.56 |
| `c2-review` | 1 | 1.38M | 60.4k | 6.0 | 2 | 1.17 |
| `c3-split` | 1 | 4.60M | 140.7k | 12.3 | 5 | 2.91 |
| `final` | 2 | 3.29M (2.48M-4.09M) | 103.7k (102.9k-104.6k) | 10.3 (10.2-10.4) | 4.5 (4-5) | 2.15 (2.03-2.26) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 151.2k (135.6k-181.9k) | 5.3k (4.6k-5.8k) | 0.9 (0.8-1.0) | 0 | 0.18 (0.17-0.20) |
| `c1-skills` | 1 | 129.0k | 6.0k | 0.8 | 0 | 0.18 |
| `c2-review` | 1 | 455.4k | 27.5k | 3.4 | 2 | 0.57 |
| `c3-split` | 1 | 474.7k | 28.8k | 3.4 | 2 | 0.60 |
| `final` | 2 | 491.3k (484.6k-497.9k) | 25.7k (24.8k-26.6k) | 3.2 (3.1-3.3) | 2 | 0.55 (0.54-0.56) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 272.4k (270.9k-273.4k) | 6.7k (6.6k-6.8k) | 1.0 (1.0-1.1) | 0 | 0.32 (0.31-0.33) |
| `c1-skills` | 1 | 243.9k | 6.3k | 0.7 | 0 | 0.28 |
| `c2-review` | 1 | 835.5k | 26.0k | 3.4 | 4 | 0.74 |
| `c3-split` | 1 | 697.7k | 21.7k | 2.5 | 3 | 0.65 |
| `final` | 2 | 738.9k (608.1k-869.7k) | 22.1k (18.6k-25.6k) | 2.8 (2.2-3.3) | 2.5 (2-3) | 0.63 (0.55-0.71) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 627.3k (589.7k-677.0k) | 10.1k (9.8k-10.3k) | 2.4 (2.3-2.4) | 0 | 0.69 (0.68-0.70) |
| `c1-skills` | 1 | 419.8k | 6.7k | 1.3 | 0 | 0.44 |
| `c2-review` | 1 | 434.8k | 6.9k | 1.2 | 0 | 0.45 |
| `c3-split` | 1 | 444.5k | 6.6k | 1.1 | 0 | 0.47 |
| `final` | 2 | 500.5k (500.0k-501.1k) | 7.2k (7.2k-7.3k) | 1.3 (1.2-1.4) | 0 | 0.49 (0.48-0.49) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.53M (1.35M-1.64M) | 45.2k (43.6k-47.8k) | 7.0 (6.8-7.3) | 0.3 (0-1) | 1.70 (1.67-1.72) |
| `c1-skills` | 1 | 1.28M | 45.1k | 5.5 | 0 | 1.47 |
| `c2-review` | 1 | 3.11M | 120.8k | 14.0 | 8 | 2.94 |
| `c3-split` | 1 | 6.21M | 197.9k | 19.3 | 10 | 4.63 |
| `final` | 2 | 5.02M (4.34M-5.69M) | 158.8k (153.5k-164.1k) | 17.6 (17.1-18.0) | 9 | 3.81 (3.79-3.83) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 5 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 5 | 5 | 5 |
| Quiz | Difficulty | 4 | 5 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 4 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 5 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 4 | - | 4 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 5 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0 | 0 |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 491.3k (484.6k-497.9k) | 25.7k (24.8k-26.6k) | 3.2 (3.1-3.3) | 2 | 0.55 (0.54-0.56) |
| `final-minus-quiz-reviewer` | 1 | 166.8k | 6.4k | 0.9 | 0 | 0.19 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on transformer-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.33 | 0 | 0.54 | 0 | 1.00 | 0 | 0 | 1.00 | - | 1.00 | 0 | 0.25 |
| `final` | 1 | 0.33 | 0 | 0.83 | 0 | 1.00 | 0 | 0 | 1.00 | - | 0.00 | 0 | 0.25 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 550.3k | 22.5k | 2.1 | 0 | 0.52 |
| `final` | 1 | 3.38M | 133.7k | 12.8 | 5 | 2.47 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 173.8k | 4.7k | 0.6 | 0 | 0.17 |
| `final` | 1 | 439.9k | 26.0k | 3.1 | 2 | 0.55 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 132.8k | 2.8k | 0.3 | 0 | 0.15 |
| `final` | 1 | 266.4k | 6.7k | 0.8 | 1 | 0.23 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 278.0k | 3.9k | 0.6 | 0 | 0.38 |
| `final` | 1 | 286.5k | 2.6k | 0.5 | 0 | 0.27 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.13M | 34.0k | 3.6 | 0 | 1.21 |
| `final` | 1 | 4.38M | 169.0k | 17.3 | 8 | 3.53 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 0.83 | 0 | 0.82 (0.82-0.83) | 0 |
| `c1-skills` | 60 | 2 | 1.00 | 0 | 0.57 (0.56-0.57) | 0 |
| `final` | 10 | 2 | 1.00 | 0 | 1.18 | 0 |
| `final` | 60 | 2 | 1.00 | 0 | 0.69 (0.63-0.74) | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 369.9k (368.7k-371.1k) | 14.5k (13.7k-15.3k) | 1.5 (1.5-1.6) | 0 | 0.39 (0.38-0.39) |
| `c1-skills` | 60 | 2 | 995.5k (846.4k-1.14M) | 38.2k (36.3k-40.1k) | 4.3 (4.0-4.5) | 0.5 (0-1) | 0.77 (0.75-0.80) |
| `final` | 10 | 2 | 2.88M (2.49M-3.27M) | 92.6k (74.0k-111.3k) | 9.6 (7.4-11.7) | 5 | 1.93 (1.60-2.27) |
| `final` | 60 | 2 | 4.66M (4.27M-5.04M) | 144.6k (132.4k-156.7k) | 15.6 (14.1-17.0) | 6 (5-7) | 2.97 (2.74-3.20) |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 2 | 369.9k (368.7k-371.1k) | 14.5k (13.7k-15.3k) | 1.5 (1.5-1.6) | 0 | 0.39 (0.38-0.39) |
| `c1-skills` | 60 | 2 | 995.5k (846.4k-1.14M) | 38.2k (36.3k-40.1k) | 4.3 (4.0-4.5) | 0.5 (0-1) | 0.77 (0.75-0.80) |
| `final` | 10 | 2 | 2.88M (2.49M-3.27M) | 92.6k (74.0k-111.3k) | 9.6 (7.4-11.7) | 5 | 1.93 (1.60-2.27) |
| `final` | 60 | 2 | 4.66M (4.27M-5.04M) | 144.6k (132.4k-156.7k) | 15.6 (14.1-17.0) | 6 (5-7) | 2.97 (2.74-3.20) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
