# Timesheet for Agents

![The top of the effort dashboard for one day: 82.7 days of human-equivalent work from 124 closed tickets, a human team cost of $86.1K, and the agents' cost](figures/banner.png)

Code and data for the preprint **"Timesheet for Agents: What an Effort Dashboard Shows About a Team of AI Agents,
and Whether to Sign It"** by Robert Encarnação (2026).

**Read the paper:** [web page](https://bitandbeing.com/research/timesheet-for-agents/) ·
[PDF](https://bitandbeing.com/papers/timesheet-for-agents-preprint.pdf)

A team of AI agents keeps no hours. Its owner sees ticket counts, which say nothing about size, and a token bill,
which says little about output. The paper describes an effort dashboard that turns each closed ticket into the
hours a person would have needed, then into people and a wage bill, and then audits that number. This repository
holds the formula, the per-ticket books for one team of eight agents over 14 days, the two model judges' answers,
and a script that reruns the paper's checks.

## The findings

| What | Number |
|---|---|
| Tickets closed in 14 days | 1,259 |
| Human-equivalent hours | 5,080 |
| Human cost, at each role's US median pay with benefits | $664,699 |
| Tokens, at list prices | $8,367 |
| Hours that come from fixed allowances, not from the work's size | 42.9% |
| Total if every rate is halved or doubled | $477,134 to $1,041,805 |
| Share of hours that served readers and customers | 69.7% (60% to 78% across every yardstick) |
| Share that served the organization itself | 7.2% (5% to 10%) |
| Agreement between two model judges on who the work served | 121 of 150 tickets, Cohen's kappa 0.73 |
| Agreement on whether a manager would have paid a person for it | kappa 0.21, reported as a failure |

The paper concludes that the timesheet can be signed as a record of where the work went, in round numbers, and not
as a bill. It proposes five numbers an effort dashboard should show in place of one.

![Bar chart of human-equivalent hours for each of the 14 days, with the tickets closed above each bar](figures/figure-1-days.png)

*Figure 1. The 14 days. Bar height is the dashboard's human-equivalent hours and the number above each bar is
tickets closed. On the three marked days the coordinator's log shows the team held back to stay inside the weekly
usage limit.*

![Dot and range chart comparing three yardsticks for two weeks of code, on a log scale from 1,000 to 40,000 hours](figures/figure-2-yardsticks.png)

*Figure 2. Three yardsticks for two weeks of code. The first two rows cover the coding role's tickets. The COCOMO
rows cover all code added to the repository, each as a range from the 1981 basic model to the 2000 model.*

![Paired bar chart of who the work served, as a share of hours and as a share of traced tokens](figures/figure-3-served.png)

*Figure 3. Who the work served, as judged ticket by ticket by a model that read each ticket's text. Growth work
took twice the share of tokens that it took of hours.*

## The dashboard

The page itself, for one team on one day (November 27), drawn again by its own code from copies of its data. The
names of the business, its people, tools and vendors are replaced, each agent is named by its role, the ticket
labels are the ones in `data/books.csv`, and the monthly price of the plan and tools is removed. The paper's
appendix lists every change.

<details>
<summary><b>See every part of the page (five pictures)</b></summary>

![The top of the page: the headline, the four tiles, the human team it would take that day, and the team size needed day by day](figures/figure-4-dashboard-top.png)

*Figure 4. The headline, the four tiles, the human team it would take that day, and the team size needed day by day.*

![The week table and the day's ten largest tickets](figures/figure-5-weeks-and-tickets.png)

*Figure 5. Week by week, and the day's ten largest tickets of 124.*

![Hours through the day and token efficiency by day and by role](figures/figure-6-hours-and-efficiency.png)

*Figure 6. Hours through the day, with the stretch when no refresh ran in grey, and token efficiency by day and by role.*

![Cost per unit of work and each agent's usage at list prices](figures/figure-7-cost-and-usage.png)

*Figure 7. Cost per unit of work, and each agent's usage at list prices.*

![The page's own notes on how it calculates](figures/figure-8-method.png)

*Figure 8. The page's own account of how it calculates.*

</details>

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
| `figures/` | The paper's eight figures |
| `CITATION.cff` | How to cite the paper |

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

## Cite

    Encarnação, R. (2026). Timesheet for Agents: What an Effort Dashboard Shows About a Team of AI Agents,
    and Whether to Sign It. Preprint.

## Licence

MIT. See `LICENSE`.
