"""Small helpers shared by lakes.py and lakes_content.py: dates, feet, tables and target levels."""
from datetime import date

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def ft(v): return f'{v:,.1f}'
def nice(d): return f'{MONTHS[d.month - 1]} {d.day}, {d.year}'
def iso(s): return date.fromisoformat(s[:10])
def when(s):
    d = nice(iso(s))
    if '|' in s: return f'{d}, {s.split("|")[1].replace("AM", "a.m.").replace("PM", "p.m.")}'
    if 'T' in s:
        h = int(s[11:13]); return f'{d}, {h % 12 or 12} {"a.m." if h < 12 else "p.m."}'
    return d
def feet(v): return f'{ft(v)} {"foot" if ft(v) == "1.0" else "feet"}'
def change(v): return 'n/a' if v is None else 'no change' if abs(v) < 0.05 else f'{"up" if v > 0 else "down"} {ft(abs(v))} ft'
def gap(diff, name): return f'right at {name}' if abs(diff) < 0.05 else f'{feet(abs(diff))} {"above" if diff > 0 else "below"} {name}'


def curve(points):
    """Target level that changes with the date: points = [('01-01', feet), ...], straight lines in between."""
    xs = [((date(2023, int(p[:2]), int(p[3:])) - date(2023, 1, 1)).days, v) for p, v in points]
    def f(d):
        x = (date(2023, d.month, 28 if (d.month, d.day) == (2, 29) else d.day) - date(2023, 1, 1)).days
        for (a, va), (b, vb) in zip(xs, xs[1:]):
            if a <= x <= b: return round(va + (vb - va) * (x - a) / (b - a), 1)
        return xs[-1][1]
    return f


def table(heads, rows, right=(), nowrap=()):
    cl = lambda i: ' class="r"' if i in right else ' class="d"' if i in nowrap else ''
    return ('<div class="lk-t"><table><thead><tr>' + ''.join(f'<th{cl(i)}>{h}</th>' for i, h in enumerate(heads)) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td{cl(i)}>{x}</td>' for i, x in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table></div>')
