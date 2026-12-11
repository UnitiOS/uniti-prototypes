# Uniti — research prototypes, August – October 2026

This repository holds the two research prototypes of Uniti, built between
22 August and 22 October 2026. They were made to find out what shape a
system for running a business should take, and whether that shape works.
They are not a product: they were built to try ideas and to see where those
ideas broke. Both are closed.

The idea under test was the same throughout:

- **Facts go into an append-only log.** Nothing in it is ever changed or
  deleted. Every statement says when it became true in the world and when
  it was recorded, so any number can be read as it stood on any day, and as
  it was known on any day. A correction is a new statement that withdraws
  the old one.
- **A business's logic lives in a graph, not in code.** What the business
  records and how its numbers are worked out is written as data (LinkML plus
  a small rule vocabulary of Uniti's own).
- **Numbers are derived.** A compiler turns the graph into tables built from
  the log. The tables can be dropped and rebuilt at any time, and every
  number can be traced back to the statements behind it.

```mermaid
flowchart LR
    P1["Prototype 1<br/>22 Aug – 12 Sep"] --> A["Prototype 2,<br/>first attempt<br/>16 – 17 Sep"] --> P2["Prototype 2<br/>17 Sep – 22 Oct"] --> S["Uniti Standard v0.1.0<br/>written 17 – 22 Oct"]
```

---

## Prototype 1 — showing the idea (22 August – 12 September 2026)

**The question:** can the idea be shown working end to end, on one
business, to people who are not technical?

**What was built:**

- **The kernel:** three tables in PostgreSQL — `intent` (who acted, and
  why), `entity` (identity only), and `assertion` (one fact per row, with
  its two times, its source, and what it withdraws). Database triggers
  refuse every `UPDATE`, `DELETE`, and `TRUNCATE`; there is one way in.
- **A graph written by hand** for a made-up business, Sorella Gelato: its
  stock, deliveries, production batches, till sales, and stocktakes, with
  rules for totals, unit conversions, and calculations.
- **A compiler** that turned the graph into SQL tables, and **a generator**
  that made input forms from it, all writing through one gate.
- **Six months of simulated data** — more than 11,700 statements.
- **A web walk in six stages**, from the business described in plain words
  to the graph, the log, the forms, the computed tables, and a dashboard,
  with two clocks on every page to read the past as it was and as it was
  known.
- **An MCP server** with eleven tools and no business words in them, so an
  AI agent could read and write any business through the same tools.
- **A presentation deck** for people who are not technical.

**What it showed, and what it left open:** the mechanisms worked together —
an append-only log, two clocks, rules as data, numbers traced to their
facts. But the graph had been written by hand and shaped to fit the
compiler, the data was simulated, and the interface only showed what the
system did. Whether a graph could be **built** by the people who run a
business, and whether modules from different authors could **work
together**, had not been tried.

---

## Prototype 2 — building the graph (17 September – 22 October 2026)

**Four goals**, written on 17 September:

1. **A Studio as the way in** for building a graph, in place of graphs
   written by hand.
2. **A modular graph**, so that people can load and share graphs for their
   own cases, and the system can grow by collaboration.
3. **A universal standard and a core graph**, found through evidence, not
   fixed at the start.
4. **A compiler and generator that grow with the graph** — the reverse of
   prototype 1, where the graph bent to fit the compiler.

**A first attempt** (16 – 17 September, tag `p2-attempt-1`) was abandoned.
It had added a second gate, a separate linter, and an agent that wrote YAML
directly. Its lessons shaped the rest: widen the gate that exists instead of
adding one; one judge only; an import pins a frozen version; an agent works
through a closed list of steps; a construct enters the graph together with
what runs it.

### How it went

| When | What was tried | What was found |
|---|---|---|
| 17 – 19 Sep | **Foundations:** modules as frozen versions; imports pinned to exact versions; applications composed from modules; refusals as data, each with its way out | A module pinned to `A@v1` does not change when `A@v2` is frozen; one number traced back to its statements across modules |
| 23 Sep | **A manual Studio:** a draft changed only through a closed list of steps, checked by the same judge as the seal | A whole application built with no YAML. The first screen, in compiler terms, was not understood at all — rebuilt the same day as a **map** of things and their relations |
| 24 – 29 Sep | **A composition test:** five modules in the styles of Odoo and ERPNext, written by agents that had not seen the system, used together by a made-up distributor | Roles shared between modules could not total across them: each module filled them differently. **Roles became a shared vocabulary for finding and connecting modules, not an automatic sum** |
| 29 Sep – 4 Oct | **An AI agent as the main author:** *the agent proposes, the system guarantees, the person approves*; business examples with their expected numbers as the contract — every example must pass before a version is frozen | In sessions where a language model played a bakery owner with no technical words, the numbers came out right; the work was then made gradual — plan, examples, rules — and the person's approval enforced at each step |
| 4 – 6 Oct | **Starting from an empty system:** a made-up camping-gear rental business | The agent built correct numbers but **modules that did not connect**. This led to four kinds of module (core, common library, community module, application), names owned by whoever first freezes them, and one kernel per business |
| 7 – 8 Oct | **A two-round test:** a community author, a business owner, and the maker of a till module, with two kernels, revising and swapping modules | Every number matched the truth fixed before the test |
| 10 – 15 Oct | **The ecosystem test:** qualified names, facets, connecting through roles, one rule with several sources; seven stories across five authors | **All seven stories passed** (15 October) |
| 17 – 22 Oct | **The Uniti Standard v0.1.0** written from what the prototypes had shown: the form of a fact, a value, a concept, a rule that computes, and their proofs, with a reference calculator | Prototype 2 closed with the standard as its main result |

The language-model calls were all recorded: about $8.40 up to 9 October,
and $2.02 for the ecosystem test.

---

## The state at closing (22 October 2026)

| Goal | Result |
|---|---|
| 1. A Studio as the way in | **Reached as an experiment.** The agent built modules from the words of the business, the system checked, the person approved — tested from an empty system and in the two-round test. Open problems remained |
| 2. A modular graph | **Reached.** Four kinds of module, frozen versions, owned names, one kernel per business. Alignment between modules and partial installation were not built |
| 3. A universal standard and a core graph | **Reached, in another form:** not a core graph inside the prototype, but a standard of its own, proved by examples and a reference calculator |
| 4. A compiler that grows with the graph | **In part.** The compiler grew with the needs found; the further mechanisms planned were not built |

**What was still open in the code:** no sign-in; forms not yet usable by a
person who is not technical; no correction screen; some totals the compiler
could not compute; no way to state that two modules mean the same thing; the
agent tried on one model family only. The full list is in
[`PROTOTYPE-2.md`](PROTOTYPE-2.md) §5 and [`P2.md`](P2.md) §6.

**The standard** is maintained in English at
https://github.com/UnitiOS/uniti-standard (tag `v0.1.0`). The folder
[`uniti-standard/`](uniti-standard/) here is its history in Indonesian, kept
as an archive.

---

## How to look at each prototype

| Tag | What it holds |
|---|---|
| `p1-final` | Prototype 1 whole; its own README describes it |
| `p2-attempt-1` | The first attempt at prototype 2, abandoned |
| `p2-final` | Prototype 2 at its closing — the state of this branch |

```
git switch --detach p1-final        # prototype 1
git switch --detach p2-attempt-1    # the first attempt at prototype 2
git switch --detach p2-final        # prototype 2 at its closing
```

**Documents of prototype 2.** Most of the working record is in Indonesian.

| Document | What it holds |
|---|---|
| [`PROTOTYPE-2.md`](PROTOTYPE-2.md) | How prototype 2 works: the pieces, the components, how to run it, and its known limits (English) |
| [`P2.md`](P2.md) | Its story to 9 October: goals, every stage, what each test found, open problems, and model costs (Indonesian) |
| [`ECOSYSTEM_PLAN.md`](ECOSYSTEM_PLAN.md) | The plan from 10 October and the ecosystem test (English) |
| [`DESIGN_NOTES.md`](DESIGN_NOTES.md) | Why the system is shaped this way — notes, not rules (Indonesian) |
| [`archived/`](archived/) | The working documents of each stage, as they were written (Indonesian) |
