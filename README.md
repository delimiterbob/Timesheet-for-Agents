# Timesheet for Agents

Code and data for the preprint "Timesheet for Agents: What an Effort Dashboard Shows About a Team of AI Agents,
and Whether to Sign It".

A team of AI agents keeps no hours. The paper describes an effort dashboard that turns each closed ticket into
the hours a person would have needed, and then audits that number. This repository holds the formula, the
per-ticket books for one team of eight agents over 14 days, and a script that reruns the paper's checks.

## What is here

| File | What it is |
|---|---|
| `formula.py` | The formula, with every rate as a setting |
| `audit.py` | Reruns the paper's checks on the books. Standard library only |
| `data/books.csv` | One row per closed ticket: role, type, lines, hours, cost, tokens. 1,259 rows |
| `data/judge_answers.csv` | Two model judges' answers per ticket: who it served, would a manager have hired for it, evidence, hours |
| `data/rerun_answers.csv` | The first judge again on 150 of the tickets, twice: once unchanged, once with role tags and line counts removed |
| `data/invented_tickets.csv` | The judges' answers on 14 invented tickets with known answers |
| `data/invented_ticket_texts.csv` | The 14 invented tickets themselves: intended answer, title, description, closing comment |
| `judge_instructions.md` | What the judges were told, word for word, and what they saw of each ticket |

## Run it

    python audit.py

It prints the headline, hours by role, the arithmetic check, the totals and shares under other rates, the
model's own estimate, who the work served, the checks on the judge, the thin tickets, and the rerun without
role tags.

To see what a rate does, change it in `formula.py` and run the audit again.

## What was removed

Ticket numbers are replaced with random labels. Titles, descriptions, comments, links, labels and the judges'
free-text reasons are not included, because they describe the business. The code repository, the tracker and
the session logs are private, so three results in the paper cannot be rerun from here: the classic estimation
models on the code, the word counts for copy, and the share of token spend that fell outside the books.

## Columns of `data/books.csv`

| Column | Meaning |
|---|---|
| `id` | Random label for the ticket |
| `date` | Day the ticket closed, US Eastern time |
| `role`, `type` | The role that did the work and the kind of ticket |
| `lines_added`, `lines_deleted` | Lines changed in the commits tied to the ticket |
| `human_hours`, `human_cost` | The dashboard's figures |
| `tokens_closing_day`, `usd_closing_day` | Tokens traced to the ticket on the day it closed, and their list price |
| `tokens_window`, `usd_window` | The same over the whole 14 days |
| `minutes_created_to_done` | Minutes from creation to done |
| `was_in_progress`, `reopened` | 1 if the ticket was ever marked in progress, or reopened after done |
| `names_goal` | 1 if the claim note names the goal the work serves |
| `from_owner` | 1 if the ticket carries the owner's request label |
| `comments` | Number of comments |

## Licence

MIT. See `LICENSE`.
