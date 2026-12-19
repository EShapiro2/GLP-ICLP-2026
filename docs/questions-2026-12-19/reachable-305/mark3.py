"""Mark changed paragraphs of a working copy of the GLP paper against HEAD, as formatted text.
The marking functions are mark2.py's; plain() here is for the GLP paper's source, which writes code with \\verb."""
import re, sys, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mark2 import mark, unmark, under
CITE = {'shapiro2026types': '[TGLP]', 'shapiro2026formalising': '[GSC]', 'shapiro2026implementing': '[IGLP]', 'bachar2026networking': '[GNA]', 'shapiro2025glp': '[GLP]'}
def plain(t):
    t = re.sub(r'\\verb(.)(.*?)\1', r'\2', t)
    t = re.sub(r'~?\\cite\{([^}]*)\}', lambda m: ' ' + CITE[m[1]], t)
    t = re.sub(r'\\mypara\{([^{}]*)\}\s*', r'\1. ', t)
    for a, b in [('~', ' '), ('---', ' — '), ("``", '"'), ("''", '"'), (' \\\\', '')]:
        t = t.replace(a, b)
    t = re.sub(r'  +', ' ', t)
    assert '\\' not in t, t[t.index('\\') - 20:t.index('\\') + 60]
    return t.strip()
def line(root, p, n, head):
    if head:
        return subprocess.run(['git', '-C', root, 'show', 'HEAD:' + p], capture_output=True, text=True).stdout.split('\n')[n - 1]
    return open(os.path.join(root, p), encoding='utf-8').read().split('\n')[n - 1]
if __name__ == '__main__':
    root = sys.argv[1]; items = [l.rstrip('\n').split('|') for l in open(sys.argv[2], encoding='utf-8') if l.strip()]
    for k, (title, p, old_n, new_n) in enumerate(items, 1):
        pc = plain(line(root, p, int(new_n), False))
        if old_n == '-':            # a new table row: every cell inserted
            m = ' | '.join(under(c.strip()) for c in pc.split('&'))
        else:
            po = plain(line(root, p, int(old_n), True)); assert po != pc, title
            i = 0
            while i < len(po) and po[i] == pc[i]: i += 1
            if pc.endswith(po[i:]) and po[i - 1] == ' ':      # one insertion, at a word boundary
                ins = pc[i:len(pc) - len(po) + i]
                m = po[:i] + under(ins.rstrip()) + ' ' + po[i:]
            else:
                m = mark(po, pc)
            assert unmark(m, 'old') == re.sub(r'\s+', ' ', po), ('old', title)
            assert unmark(m, 'new') == re.sub(r'\s+', ' ', pc), ('new', title)
        head = (f'{k}. ' if len(items) > 1 else '') + title + ':'
        print(f'{head}\n\n{m}\n')
