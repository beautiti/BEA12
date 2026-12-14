#!/usr/bin/env python3
"""validate150.py - runs every pattern of PATTERNS_150.tsv through ripgrep -P.
T0 compile  | T1 verbatim fragment must match | T2 alpha-renamed fragment must match
T3 prose control line must NOT match | T4 structural negatives must NOT match
T5 Unicode renderings must match."""
import subprocess, sys, re, unicodedata

GREEK_MAP = {'varphi': 'chi', 'phi': 'gamma', 'theta': 'kappa', 'omega': 'zeta', 'Omega': 'Lambda',
             'sigma': 'rho', 'Phi': 'Gamma', 'Psi': 'Xi', 'Theta': 'Delta', 'Sigma': 'Upsilon',
             'pi': 'nu', 'tau': 'beta', 'psi': 'iota', 'lambda': 'alpha', 'mu': 'delta', 'eta': 'xi',
             'varepsilon': 'epsilon'}
LET = {'x': 'p', 't': 'r', 's': 'q', 'b': 'c', 'u': 'w', 'v': 'a', 'y': 'e', 'k': 'j', 'i': 'h',
       'm': 'n', 'f': 'l', 'g': 'o', 'd': 'z', 'X': 'Y', 'M': 'K', 'B': 'G', 'U': 'V', 'D': 'F',
       'E': 'J', 'A': 'W', 'T': 'S', 'I': 'Q', 'C': 'P'}
class InputError(Exception):
    pass


def _closing_brace(s, i):
    j = s.find('}', i)
    if j < 0:
        raise InputError('unclosed "{" starting at position %d in: %s' % (i, s))
    return j


def rename(s):
    out, i = [], 0
    while i < len(s):
        if s.startswith(r'\mathrm{', i):
            j = _closing_brace(s, i); out.append(s[i:j + 1]); i = j + 1; continue
        if s.startswith(r'\mathbb{', i):
            j = _closing_brace(s, i)
            L = s[i + 8:j]
            if not re.fullmatch(r'[A-Za-z]', L):
                raise InputError(r'unexpected \mathbb{%s} at position %d' % (L, i))
            out.append(r'\mathbb{' + ('S' if L == 'T' else L) + '}'); i = j + 1; continue
        if s[i] == '\\':
            m = re.match(r'\\([A-Za-z]+)', s[i:])
            if m:
                w = m.group(1); out.append('\\' + GREEK_MAP.get(w, w)); i += len(m.group(0)); continue
            out.append(s[i:i + 2]); i += 2; continue
        m = re.match(r'[A-Za-z]+', s[i:])
        if m:
            w = m.group(0)
            prev = s[i - 1] if i else ''
            if w == 'dt':
                out.append('d' + LET['t'])
            elif len(w) == 1:
                if w in ('C', 'L') and (s[i + 1:i + 2] == '^'):
                    out.append(w)            # C^0, L^\infty, L^1 are constants
                elif w == 'L' and prev == '_':
                    out.append(w)            # Lebesgue measure mu_L
                else:
                    out.append(LET.get(w, w))
            else:
                out.append(w)
            i += len(w); continue
        out.append(s[i]); i += 1
    return ''.join(out)


PROSE = 'the flow theta of t and b equals phi of t composed with the shift sigma u in U times Omega'

# structural negatives: (pattern id, text that must NOT match)
NEG = [
    ('P064', r'\varphi(t + s, b, x) = \varphi\bigl(t, \theta_s(c), \varphi(s, b, x)\bigr)'),
    ('P064', r'\varphi(t + s, b, x) = \varphi\bigl(t, \theta_t(b), \varphi(s, b, x)\bigr)'),
    ('P064', r'\varphi(t + t, b, x) = \varphi\bigl(t, \theta_t(b), \varphi(t, b, x)\bigr)'),
    ('P029', r'\theta_{t+s}(b) = \theta_t(\theta_t(b))'),
    ('P050', r'\theta_{t+s} = \theta_t \circ \theta_t'),
    ('P068', r'\phi(t_2, t_0, x) = \phi\bigl(t_2, t_1, \phi(t_2, t_0, x)\bigr)'),
    ('P073', r'(\sigma_t u)(s) = u(t - s)'),
    ('P073', r'(\sigma_t u)(s) = u(s)'),
    ('P066', r'\varphi(t + s, x, \omega, u) = \varphi\bigl(t, \varphi(s, x, \omega, u), \theta_t \omega, \sigma_s u\bigr)'),
    ('P066', r'\varphi(t + s, x, \omega, u) = \varphi\bigl(t, \varphi(s, x, \omega, u), \sigma_s \omega, \sigma_s u\bigr)'),
    ('P052', r'\Theta_t(b, x) = \bigl(\theta_t(x), \varphi(t, b, x)\bigr)'),
    ('P058', r'\Phi_t(u, \omega, x) = \bigl(\sigma_t u, \theta_t \omega, \varphi(t, x, u, \omega)\bigr)'),
    ('P150', r'D_x \varphi(t + s, x, \omega, u) = D_x \varphi\bigl(t, \varphi(s, x, \omega, u), \theta_s \omega, \sigma_s u\bigr) \circ D_x \varphi(t, x, \omega, u)'),
    ('P120', r'f_\tau(t, x) = f(t - \tau, x)'),
    ('P124', r'(u_1 \diamond_\tau u_2)(t) = \begin{cases} u_1(t), & t < \tau \\ u_2(t + \tau), & t \ge \tau \end{cases}'),
    ('P145', r'\lim_{t \to \infty} \mathrm{dist}_X\Bigl(\varphi\bigl(t, \theta_{t}(b), D(\theta_{-t}(b))\bigr), \, A(b)\Bigr) = 0'),
    ('P107', r'U = \overline{V}'),
    ('P143', r'A(b) = \overline{A(c)}'),
    ('P017', r'\pi_X^{-1}(b) = \{c\} \times X \cong X'),
    ('P088', r'\widetilde{\Phi}_t(t_0, x_0) = \bigl(t_0 + t, \phi(t_0 + t, t, x_0)\bigr)'),
]

# Unicode renderings that must match
UNI = [
    ('P064', 'φ(t+s, b, x) = φ(t, θ_s(b), φ(s, b, x))'),
    ('P029', 'θ_{t+s}(b) = θ_t(θ_s(b))'),
    ('P050', 'θ_{t+s} = θ_t ∘ θ_s'),
    ('P044', 'θ : ℝ × Ω → Ω'),
    ('P073', '(σ_t u)(s) = u(t + s)'),
    ('P068', 'ϕ(t₂, t₀, x) = ϕ(t₂, t₁, ϕ(t₁, t₀, x))'),
    ('P003', 'ẋ(t) = f(x(t))'),
    ('P142', 'A(b) ≠ ∅'),
    ('P066', 'φ(t+s, x, ω, u) = φ(t, φ(s, x, ω, u), θ_s ω, σ_s u)'),
    ('P120', 'f_τ(t, x) = f(t + τ, x)'),
    ('P064', 'phi(t + s, b, x) = phi(t, theta_s(b), phi(s, b, x))'),
]


class EngineError(Exception):
    pass


def rg_match(rx, text):
    """True = match (exit 0), False = no match (exit 1).
    Any other exit code (2 = error, negative = killed by a signal, anything else)
    raises EngineError with the full, untruncated stderr. Never returns a guess."""
    if rx != unicodedata.normalize('NFD', rx):
        raise EngineError('regex is not in NFD form (the text is NFD-normalized; both sides must match)')
    r = subprocess.run(['rg', '--no-config', '-P', '-c', '--regexp=' + rx, '-'],
                       input=unicodedata.normalize('NFD', text) + '\n',
                       capture_output=True, text=True)
    if r.returncode == 0:
        return True
    if r.returncode == 1:
        return False
    raise EngineError('ripgrep exit code %d\nstderr:\n%s\ntext:\n%s' % (r.returncode, r.stderr, text))


HEADER = 'id\titem\ttitle_he\tfragment_verbatim\talpha_equivalent_to\ttemplate\tregex_pcre2'


def load_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        raw = fh.read()
    if '\r' in raw:
        raise InputError('%s contains \\r (CR) characters; line endings must be \\n only' % path)
    if not raw.endswith('\n'):
        raise InputError('%s does not end with a newline (truncated file?)' % path)
    lines = raw[:-1].split('\n')
    if lines[0] != HEADER:
        raise InputError('%s: unexpected header: %r' % (path, lines[0]))
    rows, ids = [], set()
    for n, line in enumerate(lines[1:], 2):
        if line == '':
            raise InputError('%s line %d is empty' % (path, n))
        f = line.split('\t')
        if len(f) != 7:
            raise InputError('%s line %d has %d columns, expected 7' % (path, n, len(f)))
        if f[0] in ids:
            raise InputError('%s line %d: duplicate id %s' % (path, n, f[0]))
        ids.add(f[0])
        rows.append(f)
    expected = ['P%03d' % k for k in range(1, 151)]
    got = [r[0] for r in rows]
    if got != expected:
        missing = sorted(set(expected) - set(got)); extra = sorted(set(got) - set(expected))
        raise InputError('%s: ids must be exactly P001..P150 in order; missing=%s extra=%s'
                         % (path, missing, extra))
    return rows


def main(argv):
    if len(argv) != 2:
        sys.stderr.write('usage: validate150.py PATTERNS_150.tsv\n')
        return 2
    try:
        rows = load_tsv(argv[1])
        rx = {r[0]: r[6] for r in rows}          # ids verified unique in load_tsv
        unknown = sorted({pid for pid, _ in NEG + UNI} - set(rx))
        if unknown:
            raise InputError('NEG/UNI reference ids not in the TSV: %s' % unknown)
        fails = 0
        for r in rows:
            pid, frag, regex = r[0], r[3], r[6]
            ren = rename(frag)
            t1 = rg_match(regex, frag)
            t2 = rg_match(regex, ren)
            t3 = rg_match(regex, PROSE)
            if not (t1 and t2 and not t3):
                fails += 1
                print('FAIL', pid, 'T1=', t1, 'T2=', t2, 'T3=', t3, '| renamed:', ren)
        print('T0-T3: %d/%d patterns pass' % (len(rows) - fails, len(rows)))
        nf = 0
        for pid, txt in NEG:
            if rg_match(rx[pid], txt):
                nf += 1; print('NEG-FAIL', pid, txt)
        print('T4 negatives: %d/%d rejected correctly' % (len(NEG) - nf, len(NEG)))
        uf = 0
        for pid, txt in UNI:
            if not rg_match(rx[pid], txt):
                uf += 1; print('UNI-FAIL', pid, txt)
        print('T5 unicode/plain: %d/%d matched' % (len(UNI) - uf, len(UNI)))
    except (InputError, EngineError, OSError) as e:
        sys.stderr.write('validate150: ERROR (%s): %s\n' % (type(e).__name__, e))
        return 2
    return 1 if (fails or nf or uf) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
