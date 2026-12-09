"""Rerun the paper's checks on the published books. Standard library only.
Usage: python audit.py
Reads data/books.csv, data/judge_answers.csv, data/invented_tickets.csv and data/rerun_answers.csv."""
import collections, csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import formula as F

num = lambda x: float(x) if x not in ("", None) else 0.0


def load(name):
    return list(csv.DictReader(open(os.path.join(HERE, "data", name), encoding="utf-8")))


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return (po - pe) / (1 - pe)


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))]


def share(counter):
    t = sum(counter.values())
    return {k: 100 * v / t for k, v in counter.items()}


def main():
    books = load("books.csv")
    first = {r["id"]: r for r in load("judge_answers.csv") if r["judge"] == "first"}
    second = {r["id"]: r for r in load("judge_answers.csv") if r["judge"] == "second"}
    H = sum(num(r["human_hours"]) for r in books)
    print("1. Headline")
    print(f"   tickets {len(books):,}  hours {H:,.1f}  person-days {H / F.PRODUCTIVE_HOURS_A_DAY:,.0f}  "
          f"human cost ${sum(num(r['human_cost']) for r in books):,.0f}  traced tokens ${sum(num(r['usd_window']) for r in books):,.2f}")

    print("2. Hours by role, and hours per $100 of traced tokens")
    by = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for r in books:
        b = by[r["role"]]
        b[0] += 1; b[1] += num(r["human_hours"]); b[2] += num(r["usd_window"])
    for k, (n, h, u) in sorted(by.items(), key=lambda kv: -kv[1][1]):
        print(f"   {k:13s} {n:4d} {h:8.1f} {100 * h / H:5.1f}%  {100 * h / u if u else 0:6.1f}")

    print("3. The arithmetic")
    ok = allow = lines = 0
    for r in books:
        a, l = F.hours(r["role"], r["type"], num(r["lines_added"]), num(r["lines_deleted"]))
        if abs(a + l - num(r["human_hours"])) < 0.011:
            ok += 1
        if num(r["human_hours"]) > 0:
            allow += a; lines += l
    print(f"   reproduced {ok:,} of {len(books):,}  hours from lines {lines:,.1f}  from allowances {allow:,.1f} "
          f"({100 * allow / (allow + lines):.1f}%)")

    print("4. Other rates: hours, cost, coding share, content share, customer share, organization share")
    settings = [("as set", {}), ("all lines an hour halved", {"rate_x": 0.5}), ("all lines an hour doubled", {"rate_x": 2}),
                ("allowances halved", {"allowance_x": 0.5}), ("allowances doubled", {"allowance_x": 2}),
                ("coding rate alone halved", {"rate_x_by_role": {"Coding": 0.5}}),
                ("coding rate alone doubled", {"rate_x_by_role": {"Coding": 2}}),
                ("content rate alone halved", {"rate_x_by_role": {"Content": 0.5}}),
                ("content rate alone doubled", {"rate_x_by_role": {"Content": 2}})]
    for name, kw in settings:
        role, served, cost = collections.Counter(), collections.Counter(), 0.0
        for r in books:
            h = sum(F.hours(r["role"], r["type"], num(r["lines_added"]), num(r["lines_deleted"]), **kw))
            role[r["role"]] += h; served[first[r["id"]]["served"]] += h
            cost += h * F.USD_PER_HOUR.get(r["role"], F.USD_PER_HOUR["Other"])
        rs, ss = share(role), share(served)
        print(f"   {name:27s} {sum(role.values()):7,.0f} ${cost:10,.0f}  {rs['Coding']:5.1f}% {rs['Content']:5.1f}%  "
              f"{ss['customer']:5.1f}% {ss['organization']:5.1f}%")

    print("5. A model's own estimate of the hours")
    mh = {r["id"]: num(first[r["id"]]["human_hours"]) for r in books}
    role, served = collections.Counter(), collections.Counter()
    for r in books:
        role[r["role"]] += mh[r["id"]]; served[first[r["id"]]["served"]] += mh[r["id"]]
    ratios = [mh[r["id"]] / num(r["human_hours"]) for r in books if num(r["human_hours"]) > 0]
    print(f"   total {sum(mh.values()):,.0f}  coding {share(role)['Coding']:.1f}%  customer {share(served)['customer']:.1f}%  "
          f"organization {share(served)['organization']:.1f}%  ratio p10 {pct(ratios, .1):.2f} median {pct(ratios, .5):.2f} p90 {pct(ratios, .9):.2f}")

    print("6. Who the work served: tickets, share of hours, share of traced tokens")
    t = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for r in books:
        b = t[first[r["id"]]["served"]]
        b[0] += 1; b[1] += num(r["human_hours"]); b[2] += num(r["usd_window"])
    U = sum(b[2] for b in t.values())
    for k, (n, h, u) in sorted(t.items(), key=lambda kv: -kv[1][1]):
        print(f"   {k:13s} {n:4d} {100 * h / H:5.1f}% {100 * u / U:5.1f}%")

    print("7. Checks on the judge")
    for judge in ("first", "second"):
        p = [r for r in load("invented_tickets.csv") if r["judge"] == judge]
        print(f"   invented tickets, {judge} judge: {sum(r['intended'] == r['served'] for r in p)} of {len(p)}")
    both = [i for i in second if i in first]
    inward = lambda s: s in ("organization", "housekeeping")
    for field in ("served", "would_hire", "evidence"):
        pairs = [(first[i][field], second[i][field]) for i in both]
        print(f"   {field:10s} agree {sum(a == b for a, b in pairs)} of {len(pairs)}  kappa {kappa(pairs):.3f}")
    pairs = [(inward(first[i]["served"]), inward(second[i]["served"])) for i in both]
    print(f"   inward     agree {sum(a == b for a, b in pairs)} of {len(pairs)}  kappa {kappa(pairs):.3f}")
    dep = [first[r["id"]]["served"] for r in books if r["type"] == "Deploy slot"]
    print(f"   deploy slots called delivery: {dep.count('delivery')} of {len(dep)}")
    wh = collections.Counter()
    for r in books:
        wh[first[r["id"]]["would_hire"]] += num(r["human_hours"])
    print("   would a manager have hired for it (first judge, share of hours):",
          ", ".join(f"{k} {v:.1f}%" for k, v in sorted(share(wh).items(), key=lambda kv: -kv[1])))

    print("8. Thin tickets, the exchange rate and the tracker")
    thin = [r for r in books if num(r["usd_window"]) < 0.25]
    thin_day = [r for r in books if num(r["usd_closing_day"]) < 0.25]
    print(f"   under 25 cents over the window: {len(thin)} tickets, {sum(num(r['human_hours']) for r in thin):.1f} hours "
          f"({100 * sum(num(r['human_hours']) for r in thin) / H:.1f}%).  On the closing day only: {len(thin_day)}")
    xs = [100 * num(r["human_hours"]) / num(r["usd_window"]) for r in books if num(r["usd_window"]) >= 0.25 and num(r["human_hours"]) > 0]
    print(f"   hours per $100 on {len(xs):,} tickets: p10 {pct(xs, .1):.1f}  median {pct(xs, .5):.1f}  p90 {pct(xs, .9):.1f}")
    quick = [r for r in books if r["minutes_created_to_done"] != "" and num(r["minutes_created_to_done"]) < 10]
    day1 = [r for r in quick if r["date"] == min(b["date"] for b in books)]
    print(f"   closed within 10 minutes: {len(quick)}, on the first day {len(day1)} ({sum(num(r['human_hours']) for r in day1):.0f} hours)")
    re = [r for r in books if r["reopened"] == "1"]
    goal = [r for r in books if r["names_goal"] == "1"]
    print(f"   reopened: {len(re)} ({sum(num(r['human_hours']) for r in re):.1f} hours)   names its goal: {len(goal)} "
          f"({100 * sum(num(r['human_hours']) for r in goal) / H:.1f}% of hours)")


    print("9. The rerun without role tags and line counts (the first judge again, on the second judge's sample)")
    run = {name: {r["id"]: r for r in load("rerun_answers.csv") if r["run"] == name} for name in ("unchanged", "stripped")}
    ids = sorted(i for i in run["unchanged"] if i in run["stripped"] and i in first)
    hours = {r["id"]: num(r["human_hours"]) for r in books}
    sets = (("first run", first), ("unchanged", run["unchanged"]), ("stripped", run["stripped"]))
    for field in ("served", "would_hire", "evidence"):
        print(f"   {field:10s} differs on, of {len(ids)}: " + ", ".join(
            f"{sets[a][0]} vs {sets[b][0]} {sum(sets[a][1][i][field] != sets[b][1][i][field] for i in ids)}"
            for a, b in ((1, 0), (2, 0), (2, 1))))
    for name, ans in sets:
        c = collections.Counter()
        for i in ids:
            c[ans[i]["served"]] += hours[i]
        s = share(c)
        print(f"   {name:9s} customer {s.get('customer', 0):.1f}%  organization {s.get('organization', 0):.1f}%  "
              f"model hours {sum(num(ans[i]['human_hours']) for i in ids):.1f}")


main()
