import re, sys
root = sys.argv[1]
t = open(root + '/.claude/skills/teach/references/lesson-template.html').read()
css = re.search(r'<style>.*?</style>', t, re.S).group(0)
js = re.search(r'<script>.*?</script>', t, re.S).group(0)
figs = open(root + '/drafts/figures-0001.html').read()
f = re.findall(r'<figure>.*?</figure>', figs, re.S)

def chk(q, opts, ci, exp):
    lis = ""
    for i, (o, why) in enumerate(opts):
        flag = "true" if i == ci else "false"
        lis += '        <li><button type="button" data-correct="%s" data-why="%s">%s</button></li>\n' % (flag, why, o)
    return ('    <div class="check" data-check>\n      <span class="label">Check yourself</span>\n      <p>%s</p>\n'
            '      <ul class="choices">\n%s      </ul>\n      <p class="feedback" aria-live="polite"></p>\n'
            '      <details>\n        <summary>Show the answer</summary>\n        <p>%s</p>\n      </details>\n    </div>\n') % (q, lis, exp)

c1 = chk("The model is being called for step 3 of a request. How does it \"know\" the result of the step 1 tool call?",
 [("It remembers step 1 from its earlier call", "The model keeps no state between calls. Nothing is remembered unless it is sent again."),
  ("The program sent that result again in the input", "The program rebuilds the input from the saved history on every call, so step 1's result is in it."),
  ("It looks the result up in its training data", "Training ended long before this request, so the result cannot be there."),
  ("It reads the result from the booking system", "The model cannot reach any system. Only the program runs tools.")], 1,
 "Option 2. Each call is separate, and the program resends the history, step 1's result included.")
c2 = chk("A teammate wants to paste all twelve machine manuals into every request, since the window is big enough. What is the best objection?",
 [("Every step resends them, so cost rises and recall can fall", "Cost and recall both worsen as the context grows, even when everything fits."),
  ("The model rejects input longer than a few pages", "Windows hold far more than a few pages. The problem is cost and focus, not a hard refusal."),
  ("Manuals would be forgotten after the first model call", "They would be resent on each call, so they are not forgotten. That resending is what costs money."),
  ("Manual text cannot be turned into tokens at all", "Any text becomes tokens, so this is not a real objection.")], 0,
 "Option 1. Fitting is not the same as working well: every call pays for all the tokens, and the relevant detail gets harder to use among irrelevant ones.")
c3 = chk("Ana passes laser cutter training on Monday and returns Thursday. What makes the assistant know this on Thursday?",
 [("The model keeps a private memory of Ana", "The model has no memory between calls. Anything it knows must be in its input."),
  ("Monday's context window is still open", "A context window exists only inside a request. It is rebuilt on each call."),
  ("The program saved a note and loads it on Thursday", "The program writes the fact to storage on Monday and puts it into Thursday's context."),
  ("Ana's record is now part of the model's training", "Training is finished and does not change when users chat.")], 2,
 "Option 3. Memory between sessions is storage the program writes and reads, not something inside the model.")
c4 = chk("Which design is just-in-time retrieval for the manuals?",
 [("Paste every manual into the system prompt", "This loads everything up front, the opposite of just-in-time."),
  ("Ask the student to paste in the right page", "This pushes the work to the user and retrieves nothing."),
  ("Shorten every answer to save output tokens", "This trims output only. It does nothing about finding the right page."),
  ("Keep page titles, and load a page when needed", "The model sees light identifiers, and a tool loads the full page at the moment it is needed.")], 3,
 "Option 4. Light identifiers stay in context, and a tool loads the full content only when the question needs it.")

A = "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
D = "https://platform.claude.com/docs/en/build-with-claude/context-windows"
M = "https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool"

body = open(root + '/drafts/body.tpl').read()
body = body.replace('{{CSS}}', css).replace('{{JS}}', js)
for k, v in [('F0', f[0]), ('F1', f[1]), ('F2', f[2]), ('C1', c1), ('C2', c2), ('C3', c3), ('C4', c4), ('A', A), ('D', D), ('M', M)]:
    body = body.replace('{{%s}}' % k, v)
open(root + '/drafts/lesson-0001-context-and-memory-in-an-agent.html', 'w').write(body)
txt = re.sub(r'<(script|style).*?</\1>', '', body, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt)
print(len(txt.split()))
