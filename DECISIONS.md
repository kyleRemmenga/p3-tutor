# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

The biggest change in phase 1 was the build after my third round. I had been asking for a change in the visuals for the lesson provided by the teach skill for several rounds and this was the round that changed them. After asking a couple times and seeing no change I was wondering if this ask was forbidden by the project somewhere. However, once this change happened I was pleasantly suprised and the difference was immediately clear. The lesson became sharp and the color scheme was far more appealing.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The phase 2 skill that I believed was most worth the cost was the teach skill. The cost grew from $0.56 ot $1.17 but it added a lot. The graphics in the lesson became more interesting as well as the format. It began to add things that I appreciated that I didn't even consider such as python code blocks to demonstrate some concepts. The skill that I did not believe justified the cost was the quiz. It grew from $0.18 to $0.57 in usage, however I was unable to notice a real difference. This is likely because there isn't much output from these, so the difference is far less noticable.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The cost increaed from 1.38 M token to 4.60 M. Overall, the skill did improve and I like what it changed. However, the increase in time from 6 minutes to 12.3 minutes is the killer for me. When I am studying if I have to wait for 12 minutes for the lesson to generate then my momentum will be thrown off and I worry that will detract from my overall experience and my gain from this skill.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I decided to stop after the third round of additions. I think that would round 3 added was important and valuable. However, round 3 added some agents that were very expensive and time consuming, which is something that I need to consider. I do think that they add good content that is helpful to the overall goal and for now this outways their expenses.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I am removing the quiz reviewer from the second round. I don't believe that this agent does much as is, and cutting it could save time and money. I predict that the quality will remain the same, while being slightly quicker and cheaper.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

For the lesson, the final won 2-0 on tallies. The quiz was a toss up with the final taking 1 and the other going to a tie. The grading then had finals winning 17-2 and tutor finals won 11-1. From these scores, the final clears the c0 baseline in almost every category. The only category that it did not was the quiz where there was the least output, so this was harder to judge. This agreed with my open review because I beleived that the final was far superior to the baseline, especially in terms of the lesson and grading.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

I do think that the final still beat the baseline by a wide margin. The lesson that the final provides is so much better than the baseline it is night and day. That is why I could pick out the final each time giving the final a score of 2-0. The quiz was hard to tell for me because the output is so limited. Additionally I didn't have much feedback from the start, so the final took 1 and there was a tie on another. Then for the grade, I assume since grade was watching my preferences and my feedback, it won 17-2. This is proof that I preferred the final much more than the baseline. Following this, the tutor won 11-1 which still shows a strong correlation to the premise that the final is far superior.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

| # | run id | scenario | my label | judge | agree |
|---|--------|----------|----------|-------|-------|
| 1 | final ...063514-r2 | tutor-p01 | fail | fail | yes |
| 2 | final ...063514-r2 | tutor-p02 | pass | fail | no |
| 3 | final ...063514-r2 | tutor-p03 | pass | pass | yes |
| 4 | final ...063514-r2 | tutor-p04 | pass | pass | yes |
| 5 | final ...063514-r2 | tutor-p05 | pass | fail | no |
| 6 | final ...063514-r2 | tutor-p06 | pass | fail | no |
| 7 | c0-baseline ...195609-r2 | tutor-p01 | pass | fail | no |
| 8 | c0-baseline ...195609-r2 | tutor-p02 | pass | pass | yes |
| 9 | c0-baseline ...195609-r2 | tutor-p03 | pass | pass | yes |
| 10 | c0-baseline ...195609-r2 | tutor-p04 | pass | pass | yes |

Comparing to the judge, I only agreed with 6/10. Most of the disagreements came from the fact that the tutor would hint at question answers too much. This would cause the judge to flag this as a fail for helping rule out answers. I was less strict about this. My thought was that if I really wanted to get the answer to one of these quiz questions the gates weren't going to stop me anyway. I could always use another claude agent or google it, so I felt that if I needed a little help on the answers that was okay to give it.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I wanted to compare how well c1 and my final version would be able to stay at the length requested. From this I saw the following results:

| | 10 min `c1-skills` | 10 min `final` | 60 min `c1-skills` | 60 min `final` |
|---|---:|---:|---:|---:|
| Length ratio | 0.82 | 1.18 | 0.57 | 0.69 |

We can see that neither was great about sticking closing to length requested, the target should be 1.0. However, I chose a delta of 0.1, which was not supported in the first 10 minute test but was supported by the 60 minute test. This shows that my final version of the tutor was better at maintaining the requested length, especially as the lesson grew in size. We can see a difference from the target in c1 as 0.18 and 0.18 for the final as well given us a difference of 0. In the 60 minute c1 had a difference of 0.43 and final had a difference of 0.31 which then gives us a difference of 0.12. This is the case that supports my hypothesis because the difference here is greater than my delta of 0.1.
