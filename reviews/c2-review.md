# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:**

bench/runs/_live/20261119-214549-agent-architecture-m30-r1

**My thoughts:**

For this first run it was hard to find things to be critical about. In the lesson I think the red that is used to highlight some paragraphs is ugly against the blue and dark scheme that we have created. Additionally, its a little narrow and there is a lot of wasted screen. I like the links to sources that it is providing. For the quiz, I think the questions are well fitted toward the content from the lesson. Maybe a longer quiz would be the only suggestion.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Your thoughts were about the lesson's look (the red highlight against the blue and dark scheme, the narrow column with wasted screen), so a lesson reviewer with a design checklist built from them reads each draft in drafts/ with a fresh context, and the teach skill revises it in at most two passes.

### Round 2

**Run:** bench/runs/_live/20261119-221728-agent-architecture-m30-r1

**My thoughts:**

After this first run there are some big differences. I like how the lesson is wider and the red parts are more muted so they stick out less from the color scheme. The reviewer run also added some things such as python code blocks which I enjoy. I'm not noticing a significant difference in the quiz in terms of quality or content.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: You saw no difference in the quiz after the lesson reviewer, and your c1-skills review asked for questions of even difficulty, so a quiz reviewer rates every item's difficulty and checks the drafts in drafts/ with a fresh context, and the quiz skill revises in at most two passes.

### Round 3

**Run:** bench/runs/_live/20261119-223133-agent-architecture-m30-r1

**My thoughts:**

The quiz seems to be slightly better. The questions appear to be more similar in difficulty with more emphasis on the learning material. It's becoming hard to pick out specific things that are improving.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: You found the quiz better with its reviewer and are now hard-pressed to name what changed, so the last job without a loop gets one: a grade reviewer checks each draft grade for useful, sufficient feedback that matches your PREFERENCES.md, and the grade skill revises in at most two passes.

## Major review

**Run:** bench/runs/c2-review/20261119-225105-agent-architecture-m30-r1

**Live tries:**

I did a full run through where I asked for a lesson then a quiz then I was graded. The lesson was great and the quiz was very relevant so I got 5/5. However since I got 5/5, the grader didn't help much because I couldn't see how it would try to help me learn and close knowledge gaps.

### Lesson

#### Technical correctness and facts

Rating: 5

To the extent of my knowledge everything presented here is completely correct. The facts and knowledge that it provides appear to be thorough and without mistakes.

#### Pedagogy

Rating: 5

The lesson does a good job of providing theory then relating that to examples. The blocks of code to see how things are done in python is a big help in closing this gap.

#### Alignment with the learning goal

Rating: 5

I believe that everything on the pag is relevant to the learning goal. Due to my preferences, the lessons are direct and to the point so there isn't many wasted words.

#### Overall quality

Rating: 5

All aspects of this appear to be as good as I could ask. I don't have any more feedback regarding the content or style, and it matches my preferences.

### Quiz

#### Difficulty

Rating: 5

I believe that the quiz provides adequate difficulty based on the content provided. The quiz is not too difficult, but it does a good job of summarizing the content from the lesson.

#### Coverage of the lesson's core

Rating: 4

The coverage was very good. However, since the lesson covers so much and the quiz is only 5 questions there was bound to be one left out. The gap that I noticed was in retrieval where I the quiz doesn't have a relevant question.

#### Wording and possible misreadings

Rating: 5

I think that the quiz questions and answers are all clear. I am not noticing anywhere where someone who read the lesson might mistake the question or answers.

#### Writing quality

Rating: 5

The writing quality is great. I can't see anywhere where I would provide feedback.

#### Alignment with the learning goal

Rating: 5

The questions came right off of the lesson provided. Since the lesson was aligned closely the questions here are all aligned well too.

### Feedback

#### Useful

Rating: 5

The grader provides the answer as well as why it is the answer. No notes.

#### Explains enough

Rating: 4

The grader is really direct which follows my preferences. However some of these responses are very simple. I might like a little more back, however its hard to judge the grader because it was following my earlier directions.

#### Personalized to how I like things explained

Rating: 5

The grader follows my preferences very well. Almost too well, where its making me realize that I might like a little bit more of an explanation.

### Compared with the previous step

Overall the output was better than the previous step. However, this may have received a lower grade average. This is because I feel like I am slightly shifting my preferences as I read some of the output. The skills seem to follow my directions very well, to the point where I might need to introduce a little more nuance.

### What the next step should fix

The next step should take a step back to apply some of my preferences a little gentler. Maybe I should change them slightly however I am afraid this will disrupt the process. It would be nice if the tutor could learn where to apply which preferences so that it wasent so black and white across the board.
