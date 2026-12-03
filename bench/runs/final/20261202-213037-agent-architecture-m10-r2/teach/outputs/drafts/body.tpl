<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="p3-minutes" content="10">
  <meta name="p3-objective" content="O3">
  <title>Context and memory in an agent</title>
  {{CSS}}
</head>
<body>
<main>

  <header>
    <div class="kicker">Lesson 1 &middot; 10 minutes</div>
    <h1>Context and memory in an agent</h1>
    <p class="lead">By the end of this lesson you can decide what the makerspace assistant keeps in context during a request, what it saves between sessions, and how it finds the right manual page.</p>
    <div class="meta">
      <span>Objective O3: context and memory in an agent</span>
      <span>About 10 minutes</span>
    </div>
    <div class="box mission">
      <span class="label">Why this matters for you</span>
      <p>Your assistant must answer from long manuals and remember each student's training between visits, on a small budget. Those are context, memory and retrieval choices, and you will defend them at your design review.</p>
    </div>
  </header>

  <section id="warm-up">
    <h2>Warm-up <span class="section-time">1 min</span></h2>
    <div class="check">
      <span class="label">Recall</span>
      <p>In the agent loop, who runs a tool, the model or the program? And is each step one model call, or part of one long call?</p>
      <details>
        <summary>Check your answer</summary>
        <p>The program runs the tool. Each step is a separate model call. That second fact is the key to everything below.</p>
      </details>
    </div>
  </section>

  <section id="s1">
    <h2>What the model sees, and what is kept between steps <span class="section-time">3 min</span></h2>
    <p>The <dfn>context</dfn> is the set of tokens given to the model on one call (<a href="{{A}}">Anthropic</a>). A <dfn>token</dfn> is a small piece of text, often a word or part of one. Context includes the system prompt, the tool descriptions, the message history and the model's own earlier outputs. The <dfn>context window</dfn> is the limit on how many tokens that can be, and the response counts toward it (<a href="{{D}}">Claude docs</a>).</p>
    <p>The model keeps nothing between calls. At each step the program builds the input again, with all previous history plus the new message, and sends it (<a href="{{D}}">Claude docs</a>). So "memory" within a request is only the pile of text the program chooses to resend.</p>
    <p>That pile has a price. Model usage is typically charged per token, and every call sends the whole pile. A long context makes every later step more expensive, which matters for your sponsor's budget.</p>
{{F0}}
{{C1}}
    <div class="box misconception">
      <span class="label">A common mix-up</span>
      <p>"The model remembers what we did earlier." It feels true because chat is smooth. But the program resends the earlier text each time. If the program drops it, the model has no trace of it.</p>
    </div>
  </section>

  <section id="s2">
    <h2>Context is a limited resource <span class="section-time">2 min</span></h2>
    <p>A bigger window does not mean you can pour everything in. Anthropic reports that as the token count grows, the model's ability to recall information from the context decreases. They call this <dfn>context rot</dfn> and say context must be treated as a finite resource with diminishing returns (<a href="{{A}}">Anthropic</a>).</p>
    <p>So the design goal is the smallest set of useful tokens: cheaper per step, and easier for the model to use. When a request runs close to the limit, <dfn>compaction</dfn> summarizes the history and starts a new window with the summary.</p>
{{C2}}
  </section>

  <section id="s3">
    <h2>Between sessions: notes as memory <span class="section-time">2 min</span></h2>
    <p>When a request ends, its context is gone, and a new session starts empty. Anything the assistant should know next time must be saved by the program, outside the window, and loaded back in later. Anthropic calls this structured note-taking: the agent writes notes to memory outside the context window, and they are pulled back in at later times (<a href="{{A}}">Anthropic</a>).</p>
    <p>Anthropic's memory tool works this way: the model asks to read or write files in a memory directory, and your application carries that out and controls storage (<a href="{{M}}">Memory tool docs</a>). Save facts that outlive a request, such as training status. Do not save chatter.</p>
{{F1}}
{{C3}}
  </section>

  <section id="s4">
    <h2>Retrieval: finding the right page <span class="section-time">2 min</span></h2>
    <p><dfn>Retrieval</dfn> means fetching only the needed text from a larger store and putting it in context. One approach loads relevant data up front, before the model runs. Another, <dfn>just-in-time</dfn> retrieval, keeps lightweight identifiers such as file paths or links and loads the data at runtime with tools (<a href="{{A}}">Anthropic</a>). Mixing both is common.</p>
    <p>For the manuals, do not put them in context. Give the assistant a <code>search_manuals</code> tool that returns the two or three best passages for a query.</p>
{{F2}}
{{C4}}
  </section>

  <section id="practice">
    <h2>Worked example and practice <span class="section-time">3 min</span></h2>
    <div class="box worked">
      <span class="label">Worked example</span>
      <p>Ana asks: "Can I use the laser cutter Friday at 3 pm, and what are the settings for 3 mm acrylic?"</p>
      <ol>
        <li><strong>Call 1.</strong> Context: system prompt, tool descriptions, Ana's question, and a saved note loaded at the start: "Ana: laser cutter trained." The model requests <code>check_calendar</code>.</li>
        <li><strong>Call 2.</strong> The program adds the request and the calendar result, and resends everything. The model requests <code>search_manuals</code>.</li>
        <li><strong>Call 3.</strong> The program adds the search and only the returned passage, not the manual. The model writes the answer.</li>
        <li><strong>After.</strong> The context is discarded. The program saves a note only if something is worth keeping, such as "Ana booked laser cutter Friday."</li>
      </ol>
      <p>Each part maps to a layer: the growing pile (calls 1 to 3) is context, the loaded and saved notes are memory between sessions, and the passage is retrieval.</p>
    </div>
    <div class="check">
      <span class="label">Your turn</span>
      <p>Ben asks: "Book the 3D printer for next week, and how do I load PETG filament?" Step 1 is given: the program loads Ben's saved note. What is in context at the final call, what should be saved, and what should be retrieved?</p>
      <details>
        <summary>Show a solution</summary>
        <p>Context at the final call: system prompt, tools, Ben's note, his question, the booking request and result, the search request, and the filament passage. Save: the booking, and any training status learned. Retrieve: only the PETG passage from the 3D printer manual, not the whole manual.</p>
      </details>
    </div>
  </section>

  <section id="summary">
    <h2>Summary <span class="section-time">1 min</span></h2>
    <div class="box summary">
      <ul>
        <li>Context is what the model sees on a call; the program rebuilds and resends it every step.</li>
        <li>Keep it small: cost and recall both get worse as it grows.</li>
        <li>Between sessions, memory is notes the program saves and reloads.</li>
        <li>Retrieval loads only the needed manual passage, when it is needed.</li>
      </ul>
      <p><strong>Say it in your own words:</strong> why does the assistant remember Ana on Thursday, if the model keeps nothing?</p>
    </div>
  </section>

  <section id="further" class="go-further">
    <h2>Go further</h2>
    <p><strong>Read next:</strong> <a href="{{A}}">Effective context engineering for AI agents</a>, the best single source on everything above.</p>
    <ul>
      <li><a href="{{D}}">Context windows</a>: how history accumulates, and compaction.</li>
      <li><a href="{{M}}">Memory tool</a>: a file-based design for notes between sessions.</li>
    </ul>
  </section>

  <footer class="closing">
    <p>Anything unclear? Ask me in the chat; I can explain any part again, another way, or go deeper.</p>
    <p>A short quiz on this lesson is ready (quiz 0002): ask me for it when you want to check what stuck.</p>
  </footer>

</main>
{{JS}}
</body>
</html>
