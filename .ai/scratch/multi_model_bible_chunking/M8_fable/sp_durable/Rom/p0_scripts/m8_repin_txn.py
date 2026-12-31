"""One-off journaled re-pin of the M8 operator checkpoint (Romans start).
Mirrors the 2026-11-03 transaction M8_REPIN_d7434cc27cd78f77 (same field set).
Default: dry run (writes candidates + plan to the scratch dir, mutates nothing).
--apply --plan-sha <sha>: exclusive lock, atomic replace, postchecks, digest-safe rollback.
"""
import argparse, ast, copy, hashlib, json, os, subprocess, sys
from pathlib import Path
import yaml

GOV = Path('C:/Users/lowel/.agent-governance')
REG = GOV / 'ACTIVE_WORKTREES.yaml'
CODE = GOV / 'm8_operator_reconciliation.py'
SCR = Path(__file__).resolve().parent
TARGET = 'logos-t423-m8-fable'
BEFORE = {'ACTIVE_WORKTREES.yaml': '739ea56f1ee199419aec699e653ecd22d7379fae61ef95e695989c8a792d9d74',
          'm8_operator_reconciliation.py': '7b6c420bfaa27218e3a997756cb667739a958b5e5152c081d763d7f94a826d0f'}
OLD = {'head': '563ce82d4dd8e9af902b2469d3cb131105bc02bd',
       'remote_head': '563ce82d4dd8e9af902b2469d3cb131105bc02bd',
       'commits_after_historical': 33, 'commits_beyond_remote': 0,
       'checkpoint_kind': 'local_committed_remote_full; pushed, origin equals head',
       'progress/books_completed': 28, 'progress/current_book': 'John'}
NEW = {'head': '8e5e4534676ec41c8afb1b0ba0bdfddeeebe0686',
       'remote_head': '8e5e4534676ec41c8afb1b0ba0bdfddeeebe0686',
       'commits_after_historical': 35, 'commits_beyond_remote': 0,
       'checkpoint_kind': 'local_committed_remote_full; pushed, origin equals head',
       'progress/books_completed': 29, 'progress/current_book': 'Rom'}
AUTH = 'lowell_chat_2026-12-08_m8_operator_repin_rom'
APPEND = (' 2026-12-08: Lowell authorized in chat (' + AUTH + ') re-pinning this operator checkpoint to HEAD '
          '8e5e4534676ec41c8afb1b0ba0bdfddeeebe0686 (John close c05f391f, README 8e5e4534), pushed so origin '
          'equals HEAD, 29/66 with Romans current; applied by a one-off journaled transaction because the '
          'lifecycle adapter denies this identity. The status inventory fields remain the 2026-10-22 observation.')
ALLOWED = {('entries', 0, 'evidence'), ('entries', 0, 'operator_reconciliation', 'current_evidence'),
           ('entries', 0, 'operator_reconciliation', 'head'), ('entries', 0, 'operator_reconciliation', 'remote_head'),
           ('entries', 0, 'operator_reconciliation', 'commits_after_historical'),
           ('entries', 0, 'operator_reconciliation', 'progress', 'books_completed'),
           ('entries', 0, 'operator_reconciliation', 'progress', 'current_book'),
           ('entries', 0, 'operator_reconciliation', 'implementation_pins', 'm8_operator_reconciliation.py')}
sha = lambda b: hashlib.sha256(b).hexdigest()

def die(m):
    print(json.dumps({'status': 'fail', 'error': m})); sys.exit(2)

def diff(a, b, p=()):
    if type(a) != type(b): return {p}
    if isinstance(a, dict):
        out = set()
        for k in set(a) | set(b):
            if k not in a or k not in b: out.add(p + (k,))
            else: out |= diff(a[k], b[k], p + (k,))
        return out
    if isinstance(a, list):
        if len(a) != len(b): return {p}
        out = set()
        for i, (x, y) in enumerate(zip(a, b)): out |= diff(x, y, p + (i,))
        return out
    return set() if a == b else {p}

def build():
    rb, cb = REG.read_bytes(), CODE.read_bytes()
    for n, b in (('ACTIVE_WORKTREES.yaml', rb), ('m8_operator_reconciliation.py', cb)):
        if sha(b) != BEFORE[n]: die('precondition digest mismatch: ' + n)
    if b'\r' in rb or b'\r' in cb: die('CR bytes present; refusing')
    reg = yaml.safe_load(rb.decode('utf-8'))
    hits = [i for i, e in enumerate(reg['entries']) if e.get('id') == TARGET]
    if hits != [0]: die('target identity not unique at index 0: %r' % hits)
    for e in reg['entries']:
        if e.get('id') != TARGET and TARGET in json.dumps(e.get('id')): die('ambiguous id')
    e = reg['entries'][0]; r = e['operator_reconciliation']
    cur = {k: (r['progress'][k.split('/')[1]] if '/' in k else r[k]) for k in OLD}
    if cur != OLD: die('expected-before values differ: %r' % cur)
    if e['evidence'] != r['current_evidence']: die('evidence != current_evidence before')
    # code: single EXPECTED line, repr round-trip must be exact
    lines = cb.decode('utf-8').split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith('EXPECTED = ')]
    if len(idx) != 1: die('EXPECTED line not unique')
    exp = ast.literal_eval(lines[idx[0]][len('EXPECTED = '):])
    if 'EXPECTED = ' + repr(exp) != lines[idx[0]]: die('EXPECTED repr round-trip not exact')
    body = {k: v for k, v in r.items() if k != 'implementation_pins'}
    if json.dumps(body, sort_keys=True) != json.dumps(exp, sort_keys=True): die('EXPECTED != registry record before')
    nexp = copy.deepcopy(exp)
    for k, v in NEW.items():
        if '/' in k: nexp['progress'][k.split('/')[1]] = v
        else: nexp[k] = v
    nexp['current_evidence'] = exp['current_evidence'] + APPEND
    lines[idx[0]] = 'EXPECTED = ' + repr(nexp)
    ncb = '\n'.join(lines).encode('utf-8'); ncode_sha = sha(ncb)
    # registry: line-anchored edits confined to entry 0's block
    rl = rb.decode('utf-8').split('\n')
    start = [i for i, l in enumerate(rl) if l == '  - id: ' + TARGET]
    if len(start) != 1: die('entry start line not unique')
    s0 = start[0]; e0 = next(i for i in range(s0 + 1, len(rl)) if rl[i].startswith('  - id: '))
    orl = [i for i in range(s0, e0) if rl[i] == '    operator_reconciliation:']
    if len(orl) != 1: die('operator_reconciliation block not unique')
    o0 = orl[0]; o1 = next(i for i in range(o0 + 1, e0) if not rl[i].startswith('      '))
    def sub(prefix, old_tail, new_tail, top=False):
        lo, hi = (s0, o0) if top else (o0, o1)
        m = [i for i in range(lo, hi) if rl[i].startswith(prefix)]
        if len(m) != 1 or not rl[m[0]].endswith(old_tail): die('anchor failed: ' + prefix)
        rl[m[0]] = rl[m[0]][:len(rl[m[0]]) - len(old_tail)] + new_tail
    q = 'observation."'
    sub('    evidence: "', q, q[:-1] + APPEND + '"', top=True)
    sub('      current_evidence: "', q, q[:-1] + APPEND + '"')
    sub('      head: ', OLD['head'], NEW['head'])
    sub('      remote_head: ', OLD['remote_head'], NEW['remote_head'])
    sub('      commits_after_historical: ', '33', '35')
    sub('        books_completed: ', '28', '29')
    sub('        current_book: ', 'John', 'Rom')
    sub('        m8_operator_reconciliation.py: ', BEFORE['m8_operator_reconciliation.py'], ncode_sha)
    nrb = '\n'.join(rl).encode('utf-8')
    nreg = yaml.safe_load(nrb.decode('utf-8'))
    changed = diff(reg, nreg)
    if changed != ALLOWED: die('semantic diff outside allowed set: %r' % sorted(map(str, changed ^ ALLOWED)))
    ne = nreg['entries'][0]; nr = ne['operator_reconciliation']
    if ne['evidence'] != nr['current_evidence'] or nr['current_evidence'] != nexp['current_evidence']: die('evidence mirror broken')
    nbody = {k: v for k, v in nr.items() if k != 'implementation_pins'}
    if json.dumps(nbody, sort_keys=True) != json.dumps(nexp, sort_keys=True): die('new EXPECTED != new record')
    if sum(a != b for a, b in zip(rb.split(b'\n'), nrb.split(b'\n'))) != 8: die('unexpected registry line count')
    plan = {'target_id': TARGET, 'before': BEFORE,
            'after': {'ACTIVE_WORKTREES.yaml': sha(nrb), 'm8_operator_reconciliation.py': ncode_sha},
            'registry_changed_paths': sorted([list(map(str, p)) for p in changed]),
            'old_values': OLD, 'new_values': NEW, 'evidence_appended': APPEND, 'authorization': AUTH,
            'text_lines_changed': {'ACTIVE_WORKTREES.yaml': 8, 'm8_operator_reconciliation.py': 1}}
    plan['plan_sha256'] = sha(json.dumps(plan, sort_keys=True).encode())
    return plan, nrb, ncb, rb, cb

def postchecks():
    py = sys.executable; res = []
    for argv in ([py, '-B', str(GOV / 'build_m8_fable_resume_snapshot.py'), '--check'],
                 ['powershell.exe', '-NoProfile', '-File', str(GOV / 'validate_workspace_policy.ps1'), '-ScopeWorktreeId', TARGET]):
        p = subprocess.run(argv, capture_output=True)
        res.append({'argv': argv, 'exit_code': p.returncode, 'stdout_sha256': sha(p.stdout), 'stderr_tail': p.stderr.decode('utf-8', 'replace')[-300:]})
    return res

def atomic(path, data):
    tmp = path.with_name(path.name + '.m8repin.tmp')
    with open(tmp, 'xb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
    os.replace(tmp, path)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--apply', action='store_true'); ap.add_argument('--plan-sha')
    a = ap.parse_args()
    plan, nrb, ncb, rb, cb = build()
    if not a.apply:
        (SCR / 'repin_candidate_ACTIVE_WORKTREES.yaml').write_bytes(nrb)
        (SCR / 'repin_candidate_m8_operator_reconciliation.py').write_bytes(ncb)
        (SCR / 'repin_plan.json').write_text(json.dumps(plan, indent=1))
        print(json.dumps({'status': 'dry_run_ok', 'plan_sha256': plan['plan_sha256'], 'after': plan['after'],
                          'changed_paths': len(plan['registry_changed_paths'])})); return
    if a.plan_sha != plan['plan_sha256']: die('plan sha mismatch')
    tag = 'M8_REPIN_' + plan['plan_sha256'][:16]
    lock = GOV / (tag + '.lock')
    fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
    try:
        (GOV / (tag + '_ACTIVE_WORKTREES.yaml.before')).write_bytes(rb)
        (GOV / (tag + '_m8_operator_reconciliation.py.before')).write_bytes(cb)
        j = {'phase': 'applying', 'pid': os.getpid(), 'plan_sha256': plan['plan_sha256'], 'plan': plan, 'authorization': AUTH}
        jp = GOV / (tag + '.journal.json'); jp.write_text(json.dumps(j, indent=1))
        if sha(REG.read_bytes()) != BEFORE['ACTIVE_WORKTREES.yaml'] or sha(CODE.read_bytes()) != BEFORE['m8_operator_reconciliation.py']:
            die('live bytes moved before commit')
        atomic(CODE, ncb); atomic(REG, nrb)
        pc = postchecks(); j['postchecks'] = pc
        if all(x['exit_code'] == 0 for x in pc):
            j['phase'] = 'complete'
        else:
            if sha(REG.read_bytes()) == plan['after']['ACTIVE_WORKTREES.yaml'] and sha(CODE.read_bytes()) == plan['after']['m8_operator_reconciliation.py']:
                atomic(REG, rb); atomic(CODE, cb); j['phase'] = 'rolled_back'
            else:
                j['phase'] = 'postcheck_failed_live_moved_no_rollback'
        jp.write_text(json.dumps(j, indent=1))
        print(json.dumps({'status': j['phase'], 'journal': str(jp), 'postchecks': [x['exit_code'] for x in pc]}))
    finally:
        os.remove(lock)

if __name__ == '__main__':
    main()
