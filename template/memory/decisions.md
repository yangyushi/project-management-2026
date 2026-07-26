# Memory: Decisions

Write down key decisions here to maintain a clear record of why certain paths were chosen.

Valid STATUS values:

- [ACTIVE]: The decision is currently in effect and guides ongoing work.
- [SUPERSEDED]: The decision has been overturned, updated, or replaced by a newer decision.

Template:

```md
## YYYY-MM-DD: [STATUS] [Decision title]

### Context

[What is the situation or problem requiring a decision?]

### Decision

[What exact path, option, or rule was chosen?]

### Reasoning

[Why was this option chosen over the alternatives?]

```

If a decision is later changed or rendered obsolete, update the `[STATUS]` to `[SUPERSEDED]`, apply the `~~` symbol around the date and title, and append a note at the bottom linking to the new decision:

```md
## ~~YYYY-MM-DD: [SUPERSEDED] [Decision title]~~

### Context

[What is the situation or problem requiring a decision?]

### Decision

[What exact path, option, or rule was chosen?]


### Reasoning

[Why was this option chosen over the alternatives?]


### Superseded By

[Write the date and title of the newer decision that replaces this one, or explain why it was dropped.]

```
