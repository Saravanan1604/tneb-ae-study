"""Mind-map (formula family) helpers.
A map = one parent formula at the top, derived formulas branching below, the derivation step on
each arrow, and ONE metaphor object (obj) used from the parent to the last formula.
Formula shorthand (kept raw; converted when drawn): X_s or X_{ab} = subscript, x^2 or x^{n-1} = superscript."""
import re

SUP = r'\^\{([^}]*)\}|\^([0-9A-Za-zα-ω+−]+)'
SUB = r'_\{([^}]*)\}|_([0-9A-Za-zα-ω]+)'

def html(s):
    s = re.sub(SUP, lambda m: '<sup>' + (m.group(1) or m.group(2)) + '</sup>', s)
    return re.sub(SUB, lambda m: '<sub>' + (m.group(1) or m.group(2)) + '</sub>', s)

def plain(s):
    s = re.sub(SUP, lambda m: '^' + (m.group(1) or m.group(2)), s)
    return re.sub(SUB, lambda m: (m.group(1) or m.group(2)), s)

def N(f, how='', m='', *kids):
    return {'f': f, 'h': how, 'm': m, 'k': list(kids)}

def M(u, it, t, obj, tr, st, root, branches, cross, trap, q, a, chk=()):
    return {'u': u, 'it': it, 't': t, 'obj': obj, 'tr': tr, 'st': st,
            'root': {'f': root[0], 'm': root[1]}, 'br': branches, 'x': cross,
            'trap': trap, 'q': q, 'a': a, 'chk': list(chk)}
