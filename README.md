# Charts and tables, a kit of [furb](https://github.com/uael/furb2)

An answer of an agent can hold a chart, a table that you sort by a press on its head, and buttons. What you press goes to the agent as your answer.

To begin, type `/install uael/furb-visuals`.

An agent writes each of them as a fence in Markdown, so it still reads well where nothing draws it:

````markdown
```chart
Joined rows for each day
Monday | 41
Tuesday | 17
```

```table
| File | Rows |
|---|---|
| june.log | 9 |
```

```buttons
Part them now
Leave them | Leave them as they are
```
````

A row of a chart with several numbers has a bar for each, and more than 16 rows with one number are a curve, which names the row under the pointer, or the one that you press on a phone. A plain table of Markdown sorts too. A drawing of boxes and arrows that is wider than the page keeps its lines, and a press moves it.

`check.py` holds what a person sees of it, each with a planted fault. In the folder of furb: `PYTHONPATH=check uv run -q --no-project -p 3.14 --with pyte python -B ~/.furb/home/kits/visuals/check.py`
