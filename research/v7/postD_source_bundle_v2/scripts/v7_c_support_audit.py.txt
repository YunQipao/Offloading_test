"""HELD SOURCE TEXT: prospective finite C_SUPPORT_AUDIT payload.

Not an executable target, plugin loader or launch wrapper. Future integration
must be a narrow scripts.v7_public_replay mode with registrar (1,0,0,0).
Fixed imports below name the FUTURE reviewed promotion path, absent until then.
No Kernel/JointEpisode/generator/advance/fit/physical replay is used.
"""
import copy
import hashlib
import json
import math
from fractions import Fraction as F
from types import SimpleNamespace
from unittest.mock import patch

PARENT = 'V7_TEACHER_FIT_02'
CANDIDATE_SHA = 'f02de38dda2f2aa003a427798953c0b7165f6049804914ddfaca49dbf8fb3c75'


def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':'),
                                     allow_nan=False).encode()).hexdigest()


def check(ok, reason):
    if not ok:
        raise AssertionError(reason)


def expect_error(call, typ=Exception):
    try:
        call()
    except typ:
        return
    raise AssertionError('expected failure absent')


def numeric_equal(a, b):
    # Preserve exact float identity for same-state full-support controls.
    check(type(a) == type(b), 'score type changed')
    if isinstance(a, float):
        check(a.hex() == b.hex(), 'float score changed')
    else:
        check(a == b, 'score changed')


def public_payload(row):
    check(row['public_sha256'] == digest(row['public']), 'public digest')
    p = copy.deepcopy(row['public'])
    forbidden = {'seed', 'actual_work_ms', 'work_remaining', 'bucket',
                 'bucket_ms', 'phase_ms', 'hidden_state', 'reward', 'evaluator_state',
                 'host_series', 'uplink_series', 'holding'}
    def walk(x):
        if isinstance(x, dict):
            check(not (set(x) & forbidden), 'private actor input key')
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(p)
    return p


def synthetic_actual_fixture(public):
    # Public-only lawcopy, NOT an ACTUAL trajectory or a physical config recipe.
    from simulator.v7_platform.clock_config import with_clock
    from simulator.v7_platform.public_bridge import validate_law
    p = copy.deepcopy(public)
    check(p['public_model']['v6_cost_regime'] == 'FIXED_5MS', 'teacher must stay FIXED')
    cfg = with_clock({'public_model': p['public_model']}, 'ACTUAL_WALL')
    p['public_model'] = cfg['public_model']
    validate_law(p['public_model'])
    return p


def necessary_state(h):
    return (h.intervals, h.last_snapshot, h.last_usage, h.last_sequence,
            h.last_throttle, h.last_throttle_count, h.seen, h.older_unseen)


def stream_conformance(rows):
    from methods import v7_route_c as C0
    from methods import v7_c_support_eft as C  # future exact promotion only
    from simulator.v7_platform.public_bridge import validate_law
    check(rows and len(rows) == 145, 'exact paid FIT02 count; no padding')
    law = rows[0]['public']['public_model']
    full = tuple(law['phase_support_ms'])
    old = {e: C0.CreditHistory(50, 100, full, .001) for e in (1, 2, 3)}
    new = {e: C.PhaseSupportHistory(50, 100, full, .001) for e in (1, 2, 3)}
    records = []  # evaluator-owned audit material; never an actor input
    previous_time = -1
    for i, row in enumerate(rows, 1):
        p = public_payload(row)
        check(row['invocation_ordinal'] == i and p['time_ms'] > previous_time, 'stream order')
        previous_time = p['time_ms']
        validate_law(p['public_model'])
        check(p['public_model'] == law, 'public law changed across paid stream')
        check(law['v6_cost_regime'] == 'FIXED_5MS', 'raw paid stream relabeled')
        for r in sorted(p['reports'], key=lambda r: (r['snapshot_ms'], r['worker_kind'], r['worker_id'], r['sequence'])):
            check(r['snapshot_ms'] <= r['received_ms'] <= p['time_ms'], 'report causality')
            if r['worker_kind'] != 'edge': continue
            e = r['worker_id']
            old_status, new_status = old[e].ingest(r), new[e].ingest(r)
            check(old_status == new_status, 'ingest status mismatch')
            check(necessary_state(old[e]) == necessary_state(new[e]), 'C0 state mismatch')
            if new_status == 'INGESTED':
                records.append(dict(kind='snapshot', edge=e, time=r['snapshot_ms'],
                                    intervals=dict(new[e].intervals)))
        for e in (1, 2, 3):
            a = old[e].projection(p['time_ms'])
            b = {phi: C.current_projection(v, new[e].last_snapshot, p['time_ms'], phi, 50, 100)
                 for phi, v in new[e].intervals.items()}
            b = {phi: v for phi, v in b.items() if v is not None}
            check(a == b, 'current intervals mismatch')
            check(tuple(a) == new[e].support(p['time_ms'], full), 'static support/order mismatch')
            records.append(dict(kind='current', edge=e, time=p['time_ms'], intervals=b))
    return records, dict(rows=len(rows), comparison='necessary Fraction states + projection',
                         seen_ids=sum(len(h.seen) for h in new.values()))


def helper_boundaries():
    from methods import v7_route_c as O
    from methods import v7_c_support_eft as C
    for cls in (O.CreditHistory, C.PhaseSupportHistory):
        h = cls(50, 100, range(100), .001)
        r = dict(sequence=1, snapshot_ms=1, usage_cpu_ms=.1,
                 own_throttle_count=0, own_throttle_ms=0)
        h.ingest(r)
        check(h.intervals[2] == (F('49.899'), F('49.9')), 'bootstrap phi2')
        check(C.current_projection(h.intervals[1], 1, 1, 1, F(50), 100) == (F(50), F(50)), 'snapshot/reset phi1')
        check(h.ingest(r) == 'DUPLICATE', 'bare filter duplicate')
        h.ingest(dict(r, sequence=3, snapshot_ms=201, usage_cpu_ms=.3))
        check(h.ingest(dict(r, sequence=2, snapshot_ms=101, usage_cpu_ms=.2)) == 'OLDER_NOT_REWOUND', 'bare late old')
    # Pure helper witnesses: [a,b) includes a, excludes b; fractional idle,
    # multiple resets. These are algebraic fixtures, not claimed producer traces.
    check(O.reset_span(1, 101, 1, 100) == (1, 1, 1), 'reset endpoint convention')
    check(O.reset_span(1, 301, 1, 100) == (1, 201, 3), 'multiple reset count')
    check(O.project_credit((F('49.9'), F('49.9')), 1, 2, 2, F(50), 100, F(0), F(0)) == (F('49.9'), F('49.9')), 'idle no reset')
    return {'bootstrap_and_bare_ingestion': True, 'purity': 'synthetic helper fixtures only'}


class CountView:
    def __init__(self, base, counts): self.base, self.counts = base, counts
    def __getattr__(self, name): return getattr(self.base, name)
    def virtual_commit(self, *args):
        self.counts['virtual'] += 1
        return self.base.virtual_commit(*args)
    def finish(self):
        self.counts['finish'] += 1
        return self.base.finish()


class CountCommon:
    def __init__(self, base):
        self.base = base
        self.counts = dict(begin=0, virtual=0, finish=0)
    def begin_view(self, public):
        self.counts['begin'] += 1
        return CountView(self.base.begin_view(public), self.counts)


def complete_manual_action(view, score, public, accounting=None):
    from baselines.v6_policies import _best
    completed_heads = route_queries = 0
    while not view.done:
        h = view.current(); jid, mask = h['job_id'], h['mask']
        d = _best([score(view, jid, d) if mask[d] else math.inf for d in range(4)], mask)
        view.virtual_commit(jid, d)
        completed_heads += 1
        route_queries += sum(bool(x) for x in mask)
    result = view.finish()
    if result['uplink_job_id'] not in public['upload_choices']: result['uplink_job_id'] = None
    if accounting is not None:
        accounting.update(completed_heads=completed_heads, route_score_queries=route_queries)
    return result


def scoring_and_actions(fixture):
    from methods import v7_c_support_eft as C
    from baselines import v6_policies as V
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline as B
    from simulator.v7_public_api import validate_action
    p = synthetic_actual_fixture(fixture)
    original = digest(p)
    full = {e: tuple(p['public_model']['phase_support_ms']) for e in (1, 2, 3)}
    views = [B('SEPARATE', 'M0_COMMON').begin_view(copy.deepcopy(p)) for _ in range(2)]
    view = views[0]
    before_laws = digest([view.law, view.scalar.law])
    score_checks = 0; margins = []
    legal_full_queries = legal_edge_queries = 0
    while not view.done:
        h = view.current(); jid, mask = h['job_id'], h['mask']
        legal_full_queries += sum(bool(x) for x in mask)
        legal_edge_queries += sum(bool(mask[e]) for e in (1,2,3))
        direct = [V.temporal_eft(view, jid, d) if mask[d] else math.inf for d in range(4)]
        def spy(v, j, d):
            check(v is view, 'fullsupport failed original-view delegation')
            return original_eft(v, j, d)
        original_eft = V.temporal_eft
        with patch.object(V, 'temporal_eft', spy):
            got = [C.support_temporal_eft(view, jid, d, full) if mask[d] else math.inf for d in range(4)]
        for a, b in zip(direct, got): numeric_equal(a, b); score_checks += 1
        # Deterministic correctness subsets; not chosen from private phase/flow.
        subsets = {1: tuple(range(0, 100, 2)), 2: tuple(range(1, 100, 2)), 3: (0, 1, 99)}
        for e in (1, 2, 3):
            if not mask[e]: continue
            ref = copy.copy(view)
            ref.law = copy.deepcopy(view.law)
            S = subsets[e]
            weights = [F(str(view.law['phase_probabilities'][phi])) for phi in S]
            z = sum(weights)
            ref.law['phase_support_ms'] = S
            ref.law['phase_probabilities'] = tuple(float(w/z) for w in weights)
            numeric_equal(C.support_temporal_eft(view, jid, e, subsets), V.temporal_eft(ref, jid, e))
            score_checks += 1
        finite = sorted(x for x in got if math.isfinite(x))
        if len(finite) >= 2: margins.append(finite[1]-finite[0])
        d = V._best(got, mask); view.virtual_commit(jid, d)
    got_action = view.finish()
    if got_action['uplink_job_id'] not in p['upload_choices']: got_action['uplink_job_id'] = None
    manual_counts = {}
    expected = complete_manual_action(views[1], V.temporal_eft, p, manual_counts)
    check(got_action == expected, 'complete fullsupport action mismatch')
    check(digest([view.law, view.scalar.law]) == before_laws, 'global law mutated')
    check(digest(p) == original, 'public/mask mutated')
    validate_action(copy.deepcopy(p), got_action)
    # Whole wrapper path with forced full keys; width values do not enter score.
    actor = C.CSupportEFT(); actor.common = CountCommon(actor.common)
    actor._prepare_supports = lambda public: full
    actor_input = copy.deepcopy(p); actor_input_digest = digest(actor_input)
    actual = actor(actor_input)
    check(actual == B('SEPARATE', 'M0_COMMON')(copy.deepcopy(p)), 'whole actor action mismatch')
    check(actor.common.counts == dict(begin=1, virtual=len(p['location_job_order']), finish=1), 'callback counts')
    check(digest(actor_input) == actor_input_digest, 'actor input/mask mutated')
    # Width-only synthetic latent-summary fixtures: no extra actor observations.
    wide = C.PhaseSupportHistory(50,100,range(100),.001)
    narrow = C.PhaseSupportHistory(50,100,range(100),.001)
    narrow.intervals = {phi:(F(1),F(1)) for phi in range(100)}
    check(wide.support(p['time_ms'],range(100)) == narrow.support(p['time_ms'],range(100)) == tuple(range(100)), 'width-only keys changed')
    # Explicit EPS tie tests use mature _best itself, no fake raw teacher stream.
    check(V._best([1.,1.+V.EPS/2,2.,3.],[True]*4) == 0, 'EPS tie order')
    return dict(score_checks=score_checks, heads=len(p['location_job_order']),
                accounting=dict(whole_actor_call_attempts=2, whole_actor_preprocessing_entries=2,
                                manual_baseview_builds=2, manually_scored_heads=2*len(p['location_job_order']),
                                manual_route_score_queries=2*legal_full_queries + 2*legal_edge_queries + manual_counts['route_score_queries']),
                fullsupport_actions_equal=True, synthetic_non_tie_margins=margins,
                efficacy=False, clock='SYNTHETIC_ACTUAL_LAW_INTERFACE_FIXTURE')


def fault_paths(fixture):
    from methods import v7_c_support_eft as C
    from baselines import v6_policies as V
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline as B
    p = synthetic_actual_fixture(fixture)
    check(len(p['location_job_order']) >= 2, 'multi-position fixture unavailable')
    full = {e: tuple(range(100)) for e in (1, 2, 3)}
    def contradiction(public): raise C.Contradiction('injected affected check')
    a = C.CSupportEFT(); a.common = CountCommon(a.common); a._prepare_supports = contradiction
    action = a(copy.deepcopy(p))
    check(action == B('AVG_EFT','M0_COMMON')(copy.deepcopy(p)), 'prebinding AVG equivalence')
    check(a.fallback_latched and not a.audit_status()['mechanism_valid'], 'fallback not latched')
    check(a.common.counts == dict(begin=1, virtual=len(p['location_job_order']), finish=1), 'fallback double begin')
    next_p = copy.deepcopy(p); next_p['time_ms'] += 1
    a._prepare_supports = lambda public: (_ for _ in ()).throw(AssertionError('filter revived'))
    a(next_p)
    check(a.common.counts['begin'] == 2 and a.fallback_latched, 'latch episode persistence')
    for position in (0, 1):
        a = C.CSupportEFT(); a.common = CountCommon(a.common); a._prepare_supports = lambda public: full
        def broken(view, j, d, supports):
            if view.position == position: raise ArithmeticError('injected score fault')
            return V.temporal_eft(view, j, d)
        with patch.object(C, 'support_temporal_eft', broken):
            expect_error(lambda: a(copy.deepcopy(p)), ArithmeticError)
        check(a.terminal_fault and a.common.counts['begin'] == 1 and
              a.common.counts['virtual'] == position and a.common.counts['finish'] == 0,
              'partial action restart or commit')
        expect_error(lambda: a(copy.deepcopy(next_p)), RuntimeError)
        check(a.common.counts['begin'] == 1, 'terminal callback reentered')
    a = C.CSupportEFT(); a.common = CountCommon(a.common)
    expect_error(lambda: a(copy.deepcopy(fixture)), ValueError)  # untouched FIXED input
    check(a.terminal_fault and a.common.counts['virtual'] == 0, 'ACTUAL guard bypass')
    return dict(accounting=dict(whole_actor_call_attempts=8, whole_actor_preprocessing_entries=6,
                                manual_baseview_builds=0, manually_scored_heads=0,
                                manual_route_score_queries=0,
                                classification={'latched_C_calls':2,'AVG_reference_calls':1,
                                'score_fault_C_calls':2,'terminal_reject_calls':2,'FIXED_guard_C_call':1}),
                latched_before_binding=True, terminal_fault_positions=[0,1],
                fixed_teacher_rejected_by_actor=True, executed_physics=False)


def unpatched_actor_wiring(rows):
    """Real C preprocessing/filter/scorer wiring, public synthetic fixtures only.

    No patch of _prepare_supports, histories, scoring or returned actions. Only
    CountCommon wraps the unchanged common chain to count calls. Reference
    histories are independently built with C0 on the same public prefix. Stop
    at the FIRST partial-support callback, never selected by flow or truth.
    These teacher-generated public facts are interface inputs; returned actions
    are never issued or used to claim a new causal/physical trajectory.
    """
    from methods import v7_route_c as O
    from methods import v7_c_support_eft as C
    from simulator.v7_platform.actor_only_baseline import ActorOnlyBaseline as B
    from simulator.v7_public_api import validate_action
    actor = C.CSupportEFT()
    actor.common = CountCommon(actor.common)
    reference_common = B('SEPARATE', 'M0_COMMON')
    full = tuple(range(100))
    histories = {e:O.CreditHistory(50,100,full,.001) for e in (1,2,3)}
    expected_virtuals = 0
    reference_manual_queries = reference_manual_heads = 0
    for ordinal, row in enumerate(rows, 1):
        raw_digest = digest(row)
        p = synthetic_actual_fixture(public_payload(row))
        expected = {}
        for report in sorted(p['reports'], key=lambda r:(r['snapshot_ms'],r['worker_kind'],r['worker_id'],r['sequence'])):
            if report['worker_kind'] == 'edge': histories[report['worker_id']].ingest(report)
        for e in (1,2,3):
            expected[e] = tuple(histories[e].projection(p['time_ms']))
        actor_input = copy.deepcopy(p)
        input_digest = digest(actor_input)
        action = actor(actor_input)  # real, UNPATCHED _prepare_supports path
        status = actor.audit_status()
        check(status['mechanism_valid'] and not status['fallback_latched'] and not status['terminal_fault'],
              'unpatched wiring fixture silently fell back or failed')
        check(status['static_supports'] == expected, 'real actor prepared static supports differ from C0 prefix')
        for e in (1,2,3):
            check(necessary_state(actor.histories[e]) == necessary_state(histories[e]),
                  'real actor edge/report/snapshot state differs from C0 prefix')
        expected_virtuals += len(p['location_job_order'])
        check(actor.common.counts == dict(begin=ordinal, virtual=expected_virtuals, finish=ordinal),
              'unpatched wiring one-begin/virtual/finish counts')
        check(digest(actor_input) == input_digest and digest(row) == raw_digest,
              'unpatched actor mutated input/mask or original FIXED row')
        validate_action(copy.deepcopy(p), action)
        # Independent common history/view, same wrapped scoring with independently
        # derived static supports; no actor state/support value seeds reference.
        ref_view = reference_common.begin_view(copy.deepcopy(p))
        manual_counts = {}
        expected_action = complete_manual_action(
            ref_view, lambda v,j,d:C.support_temporal_eft(v,j,d,expected), p, manual_counts)
        reference_manual_queries += manual_counts['route_score_queries']
        reference_manual_heads += manual_counts['completed_heads']
        check(action == expected_action, 'real actor vs independent support/common-view action mismatch')
        if any(expected[e] != full for e in (1,2,3)):
            return dict(accounting=dict(whole_actor_call_attempts=ordinal, whole_actor_preprocessing_entries=ordinal,
                            manual_baseview_builds=ordinal, manually_scored_heads=reference_manual_heads,
                            manual_route_score_queries=reference_manual_queries),
                        prefix_rows=ordinal, first_partial_ordinal=ordinal,
                        prepared_support_sizes={e:len(expected[e]) for e in expected},
                        whole_C_actor_forwards=ordinal, counts=dict(actor.common.counts),
                        genuine_prepare_supports=True, fallback=False,
                        action_reference='independent C0 prefix + common view + wrapped scoring',
                        clock='SYNTHETIC_ACTUAL_LAW_INTERFACE_PREFIX', efficacy=False,
                        physics_created=False)
    raise AssertionError('partial-support wiring fixture NOT_AVAILABLE in paid prefix; no fake PASS')


def audit_public_payload(rows):
    """Future payload worker: PUBLIC ONLY input; no private recipe argument.

    Whole-actor calls here are synthetic interface tests, not closed-loop runs.
    Returns evaluator-only interval records plus ordinary correctness evidence.
    No success writer/ledger/permit/launch capability is implemented here.
    """
    records, stream = stream_conformance(rows)
    helpers = helper_boundaries()
    pubs = [public_payload(row) for row in rows]
    multi = next((p for p in pubs if len(p['location_job_order']) >= 2), None)
    check(multi is not None, 'no multi-head paid snapshot fixture; do not fabricate PASS')
    empty = next((p for p in pubs if not p['location_job_order']), None)
    scoring = [scoring_and_actions(multi)]
    if empty is not None: scoring.append(scoring_and_actions(empty))
    faults = fault_paths(multi)
    wiring = unpatched_actor_wiring(rows)
    completed = [x['accounting'] for x in scoring] + [faults['accounting'], wiring['accounting']]
    totals = {key:sum(x[key] for x in completed) for key in (
        'whole_actor_call_attempts','whole_actor_preprocessing_entries','manual_baseview_builds',
        'manually_scored_heads','manual_route_score_queries')}
    totals['all_baseview_builds'] = totals['whole_actor_preprocessing_entries'] + totals['manual_baseview_builds']
    totals['score_numeric_comparison_items'] = sum(x['score_checks'] for x in scoring)
    totals['all_internal_scalar_score_queries'] = None
    totals['internal_scalar_status'] = 'NOT_INSTRUMENTED; manual queries and comparison items reported separately'
    totals['status'] = 'EXACT_COMPLETED_BRANCH_COUNTS; not physical episodes/steps'
    return dict(stream=stream, helpers=helpers, scoring=scoring,
                faults=faults, unpatched_wiring=wiring, actual_call_accounting=totals,
                empty_fixture_available=empty is not None,
                efficacy=False, actual_physical_latency_tested=False), records


def failure_call_accounting():
    """Integration uses this if payload exits before returning success counts.

    No counter hooks are installed in actor methods. Unknown partial attempts
    must remain null, never zero or ALL_PASS. Runner CPU/wall stays authoritative.
    """
    return dict(status='UNKNOWN_PARTIAL_ON_EARLY_FAILURE',
                whole_actor_call_attempts=None, whole_actor_preprocessing_entries=None,
                manual_baseview_builds=None, manually_scored_heads=None,
                manual_route_score_queries=None, score_numeric_comparison_items=None,
                all_internal_scalar_score_queries=None)


def evaluator_coverage(rows, records, recipe, physical):
    """Evaluator-owned, called only AFTER public actor/helper tests finish.

    Private values never forwarded to audit_public_payload, scoring or actor.
    No restore_private_config, radio realization or environment reconstruction.
    Interval records are evaluator-owned copies from the original FIXED stream.
    """
    check(recipe['private_recipe_sha256'] == digest({k:v for k,v in recipe.items() if k != 'private_recipe_sha256'}), 'recipe checksum')
    cfg = recipe['physical_config']; law = cfg['public_model']
    check(recipe['public_model_sha256'] == digest(law), 'recipe public-law hash')
    check((cfg['service'],cfg['delta_ms']) == ('ideal_bucket',1), 'private producer mismatch')
    for row in rows:
        check(row['public_sha256'] == digest(row['public']), 'row digest')
        check(row['public']['public_model'] == law, 'every-row recipe law mismatch')
    check(physical['status'] == 'COMPLETE' and physical['required_jobs'] == 200, 'matching paid parent incomplete')
    check(physical['v6_law_sha256'] == law['v6_law_sha256'], 'physical law mismatch')
    check(len(physical['decisions']) == len(rows), 'paid parent decision count differs')
    for row, decision in zip(rows, physical['decisions']):
        check(row['public']['time_ms'] == decision['start_ms'] and
              row['teacher_action'] == decision['proposed_action'], 'parent public-time/action mismatch')
    snapshots = {(r['worker_kind'],r['worker_id'],r['sequence']):r for r in physical['report_snapshots']}
    for row in rows:
        for r in row['public']['reports']:
            canonical = snapshots[(r['worker_kind'],r['worker_id'],r['sequence'])]
            check(all(r[k] == value for k,value in canonical.items()), 'parent report mismatch')
    slots = {(r['worker'][1],r['time_ms']):r['bucket_ms'] for r in physical['trace']
             if r['event']=='cpu_slot' and r['worker'][0]=='edge'}
    phases = {i:edge['phase_ms'] for i,edge in enumerate(cfg['edges'],1)}
    quotas = {i:F(str(edge['Q_ms'])) for i,edge in enumerate(cfg['edges'],1)}
    phase_count = credit_count = ambiguous = 0
    for record in records:
        e,t = record['edge'],record['time']; phi = phases[e]
        check(phi in record['intervals'], 'true static phi excluded')
        phase_count += 1
        # Trace bucket is AFTER [t-1,t) service, BEFORE t reset. At callback t,
        # use Q exactly when t is a reset; snapshot t always uses preceding slot.
        if record['kind']=='current' and t >= phi and (t-phi)%100 == 0:
            true_lo = true_hi = quotas[e]
        elif t == 0:
            true_lo = true_hi = quotas[e]
        else:
            value = slots[(e,t-1)]
            if type(value) is int:
                true_lo = true_hi = F(value)
            else:
                # Existing trace wire is float, not the internal exact Fraction.
                # Bound rounding conservatively by adjacent binary64 values;
                # an interval overlap alone is AMBIGUOUS, never exact coverage.
                true_lo = F.from_float(math.nextafter(value,-math.inf))
                true_hi = F.from_float(math.nextafter(value, math.inf))
        lo,hi = record['intervals'][phi]
        check(not (true_hi < lo or true_lo > hi), 'credit containment false negative')
        if lo <= true_lo <= true_hi <= hi: credit_count += 1
        else: ambiguous += 1
    return dict(static_phase_checks=phase_count, credit_proved_from_wire_bounds=credit_count,
                credit_wire_ambiguous=ambiguous, true_values_exported=False,
                posterior_claim=False, scope='FIXED paid parent static phase + trace-wire credit audit only')


if __name__ == '__main__':
    raise SystemExit('HELD TEXT: requires independent C_SUPPORT_AUDIT integration/source/config/resource approvals')
