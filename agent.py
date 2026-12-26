# visuals: an agent knows from its start which fences of an answer a window draws, and window.py draws them
FIRST = {"say_draws": lambda: {
  "```chart": "a title, `| before | now`, then for each name a row `Monday | 41 | 17`",
  "```table": "a table of Markdown: a press on a row answers with its first cell",
  "```buttons": "for each a line `Part them | Yes, part them now`: a press answers with the words behind the bar"}}
