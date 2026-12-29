#!/usr/bin/env python3
"""Format again the marks of a marked-items file, with the old and the new text of each line unchanged.

1. Inserted program text (a code span) is written in the plain font, each character underlined.
2. Changes of one line that are close to each other are joined: the phrase or the formula
   is shown whole, first deleted and then inserted.
3. A change covers whole words and whole emphasis spans.

Usage: reformat_items.py IN OUT [--check]
"""
import sys, re, unicodedata

U = '\u0332'
GAP = 25          # join two changes if the unchanged text between them is at most GAP characters
ESC = set('_*[]<`~\\')


def parse(line):
    """Atoms [text, status]; status S (same), D (deleted), I (inserted)."""
    atoms, i, n, in_del = [], 0, len(line), False
    while i < n:
        if line.startswith('~~', i):
            in_del = not in_del
            i += 2
            continue
        c = line[i]
        j = i + 1
        comb = ''
        while j < n and unicodedata.combining(line[j]):
            comb += line[j]
            j += 1
        marked = U in comb
        comb = comb.replace(U, '')
        st = 'D' if in_del else ('I' if marked else 'S')
        atoms.append([c + comb, st])
        i = j
    assert not in_del, line[:80]
    return atoms


def spans(atoms):
    """Markup spans: list of (open_first, open_last, close_first, close_last, kind).
    Also returns a list 'inside' with, per atom, True if the atom is within a span or is a marker."""
    n = len(atoms)
    res, inside = [], [False] * n
    code_open = None
    stack = []  # (kind, first, last)
    i = 0
    while i < n:
        t = atoms[i][0]
        if t == '`':
            if code_open is None:
                code_open = i
            else:
                res.append((code_open, code_open, i, i, 'code'))
                code_open = None
            i += 1
            continue
        if code_open is None and t == '*':
            k = 2 if i + 1 < n and atoms[i + 1][0] == '*' else 1
            kind = 'b' if k == 2 else 'i'
            if stack and stack[-1][0] == kind:
                _, f, l = stack.pop()
                res.append((f, l, i, i + k - 1, kind))
            else:
                stack.append((kind, i, i + k - 1))
            i += k
            continue
        i += 1
    assert code_open is None and not stack, ''.join(a[0] for a in atoms)[:100]
    for f, l, cf, cl, kind in res:
        for k in range(f, cl + 1):
            inside[k] = True
        if kind == 'code':
            for k in range(f, cl + 1):
                atoms[k].append('code')
    return res, inside


def set_marker_status(atoms, sp):
    for f, l, cf, cl, kind in sp:
        inner = [atoms[k][1] for k in range(l + 1, cf) if atoms[k][0] not in ('*', '`')]
        marks = list(range(f, l + 1)) + list(range(cf, cl + 1))
        if all(atoms[k][1] == 'D' for k in marks):
            continue
        if inner and all(s == 'I' for s in inner):
            for k in marks:
                atoms[k][1] = 'I'


def units(atoms, inside):
    """Units: (first, last_exclusive, is_ws)."""
    res, n, i = [], len(atoms), 0
    while i < n:
        ws = atoms[i][0].isspace() and not inside[i]
        j = i + 1
        if ws:
            while j < n and atoms[j][0].isspace() and not inside[j]:
                j += 1
        else:
            while j < n and not (atoms[j][0].isspace() and not inside[j]):
                j += 1
        res.append((i, j, ws))
        i = j
    return res


def text_of(atoms, a, b, keep, esc=False):
    """The text of the atoms with a status in keep; with esc, an underscore outside a code span is escaped."""
    out = []
    for at in atoms[a:b]:
        if at[1] in keep:
            t = at[0]
            if esc and t[0] == '_' and len(at) == 2:
                t = '\\' + t
            out.append(t)
    return ''.join(out)


def esc_plain(line):
    """Escape the underscores of a line outside its code spans."""
    parts = re.split(r'(`[^`]*`)', line)
    return ''.join(p if p.startswith('`') else p.replace('_', '\\_') for p in parts)


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def underline(atoms, a, b):
    out, in_code = [], False
    seq = [(at[0], at[1]) for at in atoms[a:b] if at[1] in 'SI']
    # collapse whitespace
    res = []
    for t, s in seq:
        if t.isspace():
            if res and res[-1] == ' ':
                continue
            res.append(' ')
        else:
            res.append(t)
    while res and res[0] == ' ':
        res.pop(0)
    while res and res[-1] == ' ':
        res.pop()
    for t in res:
        if t == '`':
            in_code = not in_code
            continue
        if t == '*' and not in_code:
            out.append('*')
            continue
        if t[0] in ESC and (in_code or t[0] == '_'):
            out.append('\\' + t + U)
        else:
            out.append(t + U)
    return ''.join(out)


def reformat(line):
    m = re.match(r'^(\s*)(.*?)(\s*)$', line, re.S)
    lead, body, trail = m.group(1), m.group(2), m.group(3)
    if U not in body and '~~' not in body:
        return lead + esc_plain(body) + trail
    atoms = parse(body)
    sp, inside = spans(atoms)
    set_marker_status(atoms, sp)
    un = units(atoms, inside)
    changed = []
    for a, b, ws in un:
        changed.append((not ws) and any(at[1] != 'S' for at in atoms[a:b]))
    # hunks over unit indices
    hunks, k, nu = [], 0, len(un)
    while k < nu:
        if not changed[k]:
            k += 1
            continue
        start = end = k
        j = k + 1
        while j < nu:
            # find next changed unit
            q = j
            while q < nu and not changed[q]:
                q += 1
            if q == nu:
                break
            gap = norm(''.join(text_of(atoms, un[x][0], un[x][1], 'SDI') for x in range(end + 1, q)))
            if len(gap) <= GAP and not re.search(r'[.;]( |$)', gap) and '**' not in gap:
                end = q
                j = q + 1
            else:
                break
        hunks.append((start, end))
        k = end + 1
    out, pos = [], 0
    for hs, he in hunks:
        for x in range(pos, hs):
            a, b, ws = un[x]
            out.append(' ' if ws else text_of(atoms, a, b, 'SDI', True))
        a, b = un[hs][0], un[he][1]
        old = norm(text_of(atoms, a, b, 'SD', True))
        new = underline(atoms, a, b)
        parts = []
        if old:
            parts.append('~~' + old + '~~')
        if new:
            parts.append(new)
        out.append(' '.join(parts))
        pos = he + 1
    for x in range(pos, nu):
        a, b, ws = un[x]
        out.append(' ' if ws else text_of(atoms, a, b, 'SDI', True))
    return lead + ''.join(out) + trail


def old_new(line):
    atoms = parse(line.strip())
    strip = lambda s: norm(re.sub(r'[`*\\]', '', s))
    return strip(text_of(atoms, 0, len(atoms), 'SD')), strip(text_of(atoms, 0, len(atoms), 'SI'))


def main():
    src, dst = sys.argv[1], sys.argv[2]
    lines = open(src, encoding='utf-8').read().split('\n')
    out, bad, body = [], 0, False
    for n, line in enumerate(lines, 1):
        if line.startswith('# The GLP paper'):
            body = True
        if line.startswith('#') or not body:
            out.append(line)
            continue
        r = reformat(line)
        if r != line:
            o1, n1 = old_new(line)
            o2, n2 = old_new(r)
            if o1 != o2 or n1 != n2:
                bad += 1
                print('MISMATCH line', n, file=sys.stderr)
                if o1 != o2:
                    print('  old:', o1[:300], '\n  got:', o2[:300], file=sys.stderr)
                if n1 != n2:
                    print('  new:', n1[:300], '\n  got:', n2[:300], file=sys.stderr)
        out.append(r)
    open(dst, 'w', encoding='utf-8').write('\n'.join(out))
    print('lines', len(lines), 'changed', sum(a != b for a, b in zip(lines, out)), 'mismatches', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
