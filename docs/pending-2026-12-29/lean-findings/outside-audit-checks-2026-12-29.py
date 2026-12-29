"""Small, independent equation checks for the GLP / IGLP / TGLP review.

Run under Python 3.9+ with assertions enabled. No packages, files or network needed.
Only the finite, unguarded fragment used below is enumerated. The clauses in
each example already have distinct names and are used at most once per path.
The other assertions check individual formulae, not a runtime or a theorem.
"""

from collections import Counter


def writer(x):
    return isinstance(x, str) and x[0].isupper() and not x.endswith("?")


def reader(x):
    return isinstance(x, str) and x.endswith("?")


def dual(x):
    return x[:-1] if reader(x) else x + "?"


def variables(t):
    if isinstance(t, tuple):
        for x in t[1:]:
            yield from variables(x)
    elif writer(t) or reader(t):
        yield t


def apply(t, env):
    """One simultaneous application, without chasing the images."""
    if isinstance(t, tuple):
        return (t[0], *(apply(x, env) for x in t[1:]))
    return env.get(t, t)


def close(t, env):
    """Iterate only on the supplied term. All uses below are finite."""
    for _ in range(len(env) + 2):
        u = apply(t, env)
        if t == u:
            return u
        t = u
    raise ValueError("example is outside the finite closure fragment")


def pairs(sigma):
    result = dict(sigma)
    result.update({dual(x): v for x, v in sigma.items()})
    return result


def match(goal, head):
    """SO table, collapsing suspend and fail into 'not successful now'."""
    env = {}

    def walk(a, b):
        if writer(a) or writer(b):
            if writer(a) and writer(b):
                return False
            x, v = (a, b) if writer(a) else (b, a)
            assert x not in env
            env[x] = v
            return True
        if reader(a) or reader(b):
            return False
        if isinstance(a, tuple) and isinstance(b, tuple):
            return (a[0] == b[0] and len(a) == len(b)
                    and all(walk(x, y) for x, y in zip(a[1:], b[1:])))
        return a == b

    return env if walk(goal, head) else None


def explore(program, goal, old, output):
    """Enumerate every enabled Reduce and Communicate for this finite example."""
    done = []

    def visit(goals, sigma, trace):
        assert len(trace) < 16
        moved = False
        for i, a in enumerate(goals):
            for h, body in program:
                m = match(a, h)
                if m is None:
                    continue
                eta = {dual(x): v for x, v in m.items() if x in set(variables(h))}
                full = pairs(m)
                rewrite = (lambda t: close(t, full)) if old else (lambda t: apply(t, eta))
                new = {dual(x): rewrite(v) for x, v in m.items()
                       if x in set(variables(a))}
                assert not (set(new) & set(sigma))
                # Old composition applies the new map to old right sides.
                prior = {x: apply(v, new) for x, v in sigma.items()} if old else sigma
                g = goals[:i] + tuple(rewrite(b) for b in body) + goals[i+1:]
                visit(g, {**prior, **new}, trace + [("reduce", a, h)])
                moved = True
                break
        for x, v in sigma.items():
            if any(x in variables(g) for g in goals):
                visit(tuple(apply(g, {x: v}) for g in goals), sigma,
                      trace + [("communicate", x, v)])
                moved = True
        if not moved:
            assert not goals, (goals, sigma)
            done.append((close(output, pairs(sigma)), trace))

    visit((goal,), {}, [])
    return done


def check():
    program = [
        (("p", "a", "W", "U?"), (("d", "W?", "U"),)),
        (("d", "a", "yes"), ()),
        (("d", "T", "no"), (("drop", "T?"),)),
        (("drop", "a"), ()),
    ]
    for old, expected in [(True, {"yes"}), (False, {"yes", "no"})]:
        traces = explore(program, ("p", "Y", "Y?", "Z"), old, "Z")
        assert {y for y, _ in traces} == expected
        for result, trace in traces:
            print("old" if old else "marked", result, trace)

    # Items 38 and 58. The original dGLP misses Y? on the first pass.
    m = match(("p", "Y", "Y?"), ("p", "a", "W"))
    r = {dual(k): v for k, v in m.items()}
    b = ("q", "W?")
    assert apply(apply(b, m), r) == ("q", "Y?")
    assert close(b, r) == ("q", "a")

    # Items 7, 8 and 20. The ground-guarded head writer is repeated.
    m = match(("p", "a"), ("p", "X"))
    b = ("q", "X", "X")
    assert Counter(variables(apply(b, {"X?": m["X"]})))["X"] == 2
    assert apply(b, pairs(m)) == ("q", "a", "a")

    # Items 10, 46 and 59. Both polarities can occur in a fresh SO term.
    t = ("cell", ("f", "Z", "Z?"), "Y?")
    assert max(Counter(variables(t)).values()) == 1
    other = apply(t, {v: dual(v) for v in variables(t)})
    total = Counter(variables(t)) + Counter(variables(other))
    assert total["Z"] == total["Z?"] == 2

    # Item 100 with the copy at Q, so no head needs relaxed internal duality.
    # This checks the run. The subtype inequalities are in the review.
    prog = [
        (("main", "Y?"), (("p", "X"), ("c", "X?", "Y"))),
        (("p", ("r", "five")), ()),
        (("c", "A", "A?"), ()),
    ]
    paths = explore(prog, ("main", "Z"), False, "Z")
    assert {v for v, _ in paths} == {("r", "five")}
    print("copy at Q:", len(paths), "schedules, all give r(five)")

    # Full pair completion sees the nested writer left open by reader closure.
    nested = [
        (("p", ("r", "X")), (("read", "X?"),)),
        (("read", "zero"), ()),
        (("read", "five"), ()),
        (("test", "B"), (("q", "B?"),)),
        (("q", ("r", "zero")), ()),
    ]
    # Instantiate a fresh top-level clause with an extra observation of Y by
    # reading the output variable directly from the recorded substitution.
    start = (("go",), (("p", "Y"), ("test", "Y?")))
    paths = explore([start] + nested, ("go",), False, "Y")
    assert {v for v, _ in paths} == {("r", "zero")}
    sigma = {"Y?": ("r", "X"), "X?": "zero"}
    assert close(sigma["Y?"], sigma) == ("r", "X")
    assert close("Y", pairs(sigma)) == ("r", "zero")
    print("nested writer:", len(paths), "schedules, all give r(zero)")

    # Item 104. The old exact duality requirement within one term matters.
    m = match(("id", "X?", "Y"), ("id", "A", "A?"))
    assert close(("pipe", "X", "Y?"), pairs(m)) == ("pipe", "X", "X?")
    print("All finite checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions for this check.")
    check()
