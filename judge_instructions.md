# What the judges were told

Both judges got the same instructions, word for word, and answered in a fixed form: served, would_hire,
evidence, human_hours and a reason of at most 30 words. Neither judge was given the ticket's role, its
labels, its type or the dashboard's hours. The judges were not blind to the role all the same: in 1,175 of
the 1,259 tickets a line of the text began with the writer's role tag.

## What a judge saw for one ticket

- The title.
- The description, cut at 1,800 characters.
- The lines added and deleted on the shipped branch.
- The first comment, cut at 600 characters, when the ticket had more than two comments.
- The last two comments, or fewer when the ticket had fewer, each cut at 800 characters.

The 14 invented tickets in `data/invented_ticket_texts.csv` were shown the same way, with zero changed
lines, one closing comment and no role tag.

## The instructions

> You are reviewing one closed ticket from the work tracker of a small online business. The work was done by a team of AI agents with one human owner. You see the ticket's title, its description, and its first and last comments. Answer four questions about this one ticket. Judge only from what the ticket shows.
>
> 1. served: who was the first to benefit from this ticket's work? Pick exactly one.
> - customer: it changes something a reader or customer of the product sees or uses. A feature, a fix, a page, a guide, site copy, a translation, product safety wording, speed.
> - growth: it works to bring people to the product. Marketing, social posts, outreach, press lists, search research, a newsletter, ads.
> - delivery: the mechanics of shipping and running the product. A deploy or release slot, tests and build tooling, hosting, monitoring, analytics plumbing, the access needed to ship.
> - direction: a decision, spec, piece of research or review that chooses or shapes future product work. A spec, a backlog decision, a review of a planned change, research for the product.
> - business: money and legal upkeep. Finance records, spend checks, invoices, tax or legal wording, company paperwork.
> - organization: how the team itself runs. Its rules, roles, process, staffing, meetings and stand-ups, the agents' own tools and settings, dashboards and reports about the team, evaluations of the team, onboarding, writing about the team.
> - housekeeping: tracker upkeep with no work product. A duplicate, a test ticket, a ticket closed as not needed, a container closed because its parts closed, a rename or a merge.
>
> 2. would_hire: suppose every hour spent on this ticket had been paid at a normal professional wage. Would a sensible manager of a small business have assigned this ticket to a person?
> - yes: yes, about as scoped.
> - smaller: yes, but only a clearly smaller or cheaper version.
> - no: no. It was worth doing only because the work was nearly free.
> - cannot_tell: the ticket does not show enough to say.
>
> 3. evidence: what do the closing comments show?
> - shown: they say what was done and point to where (a commit, a link, a file, a number that can be checked).
> - claimed: they say it was done but show nothing that can be checked.
> - none: no work was done under this ticket.
>
> 4. human_hours: your best estimate of the hours a competent professional who already knows this product would need to do this ticket's work alone, including understanding it, doing it, checking it and writing it up. One number. Use 0 if no work was done.
>
> Then give reason: at most 30 words on why you chose served and would_hire.
