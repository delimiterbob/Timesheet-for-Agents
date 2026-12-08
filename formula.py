"""The timesheet formula, with every rate as a setting.

A closed ticket becomes human-equivalent hours in one of two ways.
  With changed lines: an allowance for its type, plus changed lines divided by a lines-an-hour rate.
  With no changed lines: a fixed number of hours for its type.
Hours become money through a loaded hourly rate for the role. Every number below is a guess that the team
wrote down. Change one and rerun audit.py to see what moves.
"""

# Lines a person writes in an hour, by role. Roles not listed use "other".
LINES_PER_HOUR = {"Coding": 25, "Content": 12, "other": 20}

# Changed lines = lines added + DELETED_WEIGHT x lines deleted, capped at LINE_CAP a ticket.
DELETED_WEIGHT = 0.5
LINE_CAP = 1000

# Allowance in hours for a ticket WITH changed lines, by type. Types not listed get DEFAULT_ALLOWANCE.
ALLOWANCE = {"Feature": 3.0, "Bug": 1.5, "Improvement": 1.5, "New guide": 2.0, "Guide": 1.0, "Copy": 1.0,
             "Ops": 0.5, "Deploy slot": 0.5, "Research": 1.0, "Other code": 1.0}
DEFAULT_ALLOWANCE = 1.0

# Hours for a ticket with NO changed lines, by type. Types not listed get DEFAULT_FIXED.
FIXED = {"Research brief": 6.0, "Research": 3.0, "Safety review": 1.5, "Decision or spec": 1.25,
         "Deploy slot": 1.0, "Guide": 2.0, "Copy": 2.0, "Marketing": 3.0, "Finance": 1.5,
         "Coordination": 3.0, "Ops": 1.0}
DEFAULT_FIXED = 1.5

# Loaded cost of one productive hour, by role, in US dollars, as it appears in the dashboard's books. The
# dashboard builds it from the median annual wage for the matching occupation, times 1.46 for benefits,
# spread over 234 working days of 5 productive hours.
USD_PER_HOUR = {"Coding": 156.60, "Content": 87.50, "Product": 128.00, "Platform": 169.67, "Marketing": 98.33,
                "Coordination": 132.00, "Finance": 104.67, "Other": 128.00}
PRODUCTIVE_HOURS_A_DAY = 5


def hours(role, kind, added, deleted, rate_x=1.0, allowance_x=1.0, rate_x_by_role=None):
    """Human-equivalent hours for one ticket, split into (allowance part, lines part).
    rate_x scales every lines-an-hour rate, allowance_x every allowance and fixed figure,
    rate_x_by_role scales one role's rate alone, for example {"Coding": 0.5}."""
    if added + deleted > 0:
        changed = min(added + DELETED_WEIGHT * deleted, LINE_CAP)
        rate = LINES_PER_HOUR.get(role, LINES_PER_HOUR["other"]) * rate_x * (rate_x_by_role or {}).get(role, 1.0)
        return ALLOWANCE.get(kind, DEFAULT_ALLOWANCE) * allowance_x, changed / rate
    return FIXED.get(kind, DEFAULT_FIXED) * allowance_x, 0.0
