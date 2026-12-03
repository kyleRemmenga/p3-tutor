import re, pathlib
root = pathlib.Path("/home/krremmenga/projects/p3-tutor/tutor")
tpl = (root / ".claude/skills/teach/references/lesson-template.html").read_text()
head = tpl[: tpl.index("</head>") + len("</head>")]
head = re.sub(r"<!--.*?-->\n", "", head, flags=re.S)
head = (head.replace("{{MINUTES}}", "15").replace("{{OBJECTIVE_ID}}", "O1")
        .replace("{{TITLE}}", "How GPUs make transformers fast"))
script = tpl[tpl.index("<script>"): tpl.index("</script>") + len("</script>")]
figs = (root / "drafts/figures-0001.html").read_text()
parts = re.split(r"<!-- plan section[^\n]*-->\n", figs)[1:]
body = (root / "drafts/lesson-body-0001.html").read_text()
for i, p in enumerate(parts, 1):
    body = body.replace("<!--FIG%d-->" % i, p.strip())
out = head + "\n<body>\n<main>\n" + body + "\n</main>\n" + script + "\n</body>\n</html>\n"
(root / "drafts/lesson-0001-gpus-and-transformers.html").write_text(out)
text = re.sub(r"<(script|style).*?</\1>", "", out, flags=re.S)
text = re.sub(r"<[^>]+>", " ", text)
print(len(text.split()), "words")
