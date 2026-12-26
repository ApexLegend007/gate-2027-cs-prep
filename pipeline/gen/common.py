"""Shared helpers for the original-question generators.
A template is a function f(rng) -> dict(text, kind, options?, answer, explain, svg?, level).
 kind 'MCQ': answer = index of the single correct option;  'MSQ': answer = sorted list of indices;  'NAT': answer = number (tol = allowed absolute error).
Every template computes its answer by code, never by hand."""
import random, html, math, itertools
REGISTRY = []

import sys, functools
ENRICH = {}
DATA = {}

def template(subj, topic, level='F'):
    """Registers a template. While it runs, its local variables are captured so that enrich.py can write a worked solution from the question's own numbers."""
    def deco(fn):
        code = fn.__code__
        @functools.wraps(fn)
        def wrapped(rng):
            cap = {}
            def tracer(frame, event, arg):
                if frame.f_code is code:
                    def local(fr, ev, ar):
                        if ev == 'return' and not cap: cap.update(fr.f_locals)
                        return local
                    return local
                return None
            old = sys.gettrace(); sys.settrace(tracer)
            try: q = fn(rng)
            finally: sys.settrace(old)
            if q.get('_done'): return q
            dt = DATA.get(fn.__name__)
            if dt and cap: q['data'] = dt(cap)
            en = ENRICH.get(fn.__name__)
            if en:
                try: q['explain'] = en(cap, q)
                except Exception as e: raise RuntimeError(f'enrich {fn.__name__}: {e!r}')
            if q['kind'] == 'MSQ':
                L = lambda idx: ', '.join(chr(65 + i) for i in idx)
                tr = [i for i in range(len(q['options'])) if i in q['answer']]; fl = [i for i in range(len(q['options'])) if i not in q['answer']]
                q['explain'] = q['explain'] + ' TRUE: ' + '; '.join(f'{chr(65 + i)}) {q["options"][i]}' for i in tr) + '.  FALSE: ' + '; '.join(f'{chr(65 + i)}) {q["options"][i]}' for i in fl) + '.'
            q['_done'] = True
            return q
        wrapped.__name__ = fn.__name__
        REGISTRY.append((fn.__name__, subj, topic, level, wrapped)); return wrapped
    return deco

def mcq(text, right, wrong, explain, svg=None, rng=None):
    opts = [right] + [w for w in dict.fromkeys(wrong) if w != right][:3]
    assert len(opts) == 4, (text, opts)
    order = list(range(4)); rng.shuffle(order)
    return dict(kind='MCQ', text=text, options=[opts[i] for i in order], answer=order.index(0), explain=explain, svg=svg)

def msq(text, pairs, explain, svg=None, rng=None):
    """pairs: list of (statement, is_true); needs at least one true statement and one false."""
    pairs = list(pairs); rng.shuffle(pairs)
    ans = [i for i, (_, t) in enumerate(pairs) if t]
    assert ans and len(ans) < len(pairs), text
    return dict(kind='MSQ', text=text, options=[s for s, _ in pairs], answer=ans, explain=explain, svg=svg)

def nat(text, value, explain, tol=0, svg=None):
    return dict(kind='NAT', text=text, answer=round(value, 6), tol=tol, explain=explain, svg=svg)

def fmt(x, nd=2):
    return str(int(x)) if abs(x - round(x)) < 1e-9 else f'{x:.{nd}f}'

# ---------------- tiny SVG toolkit
def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" font-family="system-ui,sans-serif" font-size="13">{body}</svg>'
def esc(s): return html.escape(str(s))
def node(x, y, label, r=16, fill='#eef1ff', stroke='#3347d9', dbl=False):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    if dbl: s += f'<circle cx="{x}" cy="{y}" r="{r-4}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
    return s + f'<text x="{x}" y="{y+4}" text-anchor="middle" fill="#111">{esc(label)}</text>'
def line(x1, y1, x2, y2, color='#555', arrow=False, w=1.5):
    m = ' marker-end="url(#a)"' if arrow else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{m}/>'
ARROW = '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#555"/></marker></defs>'
def text(x, y, s, anchor='middle', color='#111', size=None):
    sz = f' font-size="{size}"' if size else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}"{sz}>{esc(s)}</text>'

def graph_svg(n, edges, pos=None, weights=None, directed=False, hl=()):
    """circular layout; edges list of (u,v); weights dict (u,v)->w"""
    W = H = 240; cx = cy = 120; R = 90
    pos = pos or {i: (cx + R * math.cos(2 * math.pi * i / n - math.pi / 2), cy + R * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)}
    b = ARROW if directed else ''
    for (u, v) in edges:
        (x1, y1), (x2, y2) = pos[u], pos[v]
        d = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / d, (y2 - y1) / d
        col = '#d9480f' if (u, v) in hl or (v, u) in hl else '#555'
        b += line(x1 + ux * 16, y1 + uy * 16, x2 - ux * (18 if directed else 16), y2 - uy * (18 if directed else 16), col, directed, 2.5 if col != '#555' else 1.5)
        if weights:
            w = weights.get((u, v), weights.get((v, u)))
            b += f'<rect x="{(x1+x2)/2-9}" y="{(y1+y2)/2-9}" width="18" height="15" rx="3" fill="#fff" opacity=".9"/>' + text((x1 + x2) / 2, (y1 + y2) / 2 + 3, w, size=12, color='#b02a00')
    for i in range(n): b += node(pos[i][0], pos[i][1], chr(65 + i))
    return svg(W, H, b)

def table_html_text(headers, rows):
    """plain-text table rendered by the page as monospace"""
    w = [max(len(str(x)) for x in col) for col in zip(headers, *rows)]
    f = lambda r: ' | '.join(str(x).ljust(w[i]) for i, x in enumerate(r))
    return '```\n' + f(headers) + '\n' + '-+-'.join('-' * x for x in w) + '\n' + '\n'.join(f(r) for r in rows) + '\n```'
