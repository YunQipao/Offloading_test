"""Execute ONE charged pure-data public-contract fixture; never run physics.

The caller is responsible for exact source/config approval and resource/budget
wrapping. Unknown expected fields fail closed instead of silently passing.
"""
import argparse
import copy
import json
import sys
from pathlib import Path
from simulator.v7_public_api import build_view, validate_action, PublicContractError

EXPECTED_FIELDS = {'view_error', 'action_error', 'accepted', 'upload_choices',
                   'location_job_order', 'location_destinations', 'upload_reasons',
                   'reason', 'reason_job_id', 'retained_public_uploaded_bytes',
                   'progress_job_id', 'clone_status'}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def one(case_id, fixture_path):
    document = json.loads(fixture_path.read_text())
    cases = document['cases']
    require(len({c['id'] for c in cases}) == len(cases), 'duplicate fixture IDs')
    matched = [c for c in cases if c['id'] == case_id]
    require(len(matched) == 1, 'unknown or duplicate requested fixture')
    case = matched[0]
    expected = case['expected']
    require(isinstance(expected, dict) and bool(expected), 'missing/empty expectations')
    require(not set(expected) - EXPECTED_FIELDS,
            'unsupported expected fields: ' + repr(sorted(set(expected) - EXPECTED_FIELDS)))
    for name in ('view_error', 'action_error', 'accepted'):
        if name in expected:
            require(type(expected[name]) is bool, 'expectation must be Boolean: ' + name)
    require(isinstance(case.get('patch', {}), dict), 'patch must be an object')
    observation = copy.deepcopy(document['base_observation'])
    observation.update(copy.deepcopy(case.get('patch', {})))
    original = copy.deepcopy(observation)
    try:
        view = build_view(observation)
    except PublicContractError as ex:
        require(observation == original, 'rejected observation mutated')
        require(expected.get('view_error') is True, 'unexpected view rejection: ' + str(ex))
        require(set(expected) == {'view_error'}, 'view-error fixture has unverified extra expectations')
        return {'case': case_id, 'status': 'PASS', 'view_rejected': True,
                'error_type': type(ex).__name__, 'asserted': ['view_error']}
    require(observation == original, 'view builder mutated observation')
    require(not expected.get('view_error', False), 'expected view rejection did not occur')
    asserted = ['view_error'] if 'view_error' in expected else []
    for field in ('upload_choices', 'location_job_order', 'location_destinations',
                  'upload_reasons', 'clone_status'):
        if field in expected:
            require(view[field] == expected[field], 'mismatched public field: ' + field)
            asserted.append(field)
    if 'reason' in expected:
        jid = expected.get('reason_job_id', case.get('action', {}).get('uplink_job_id'))
        if jid is None:
            require(len(view['descriptors']) == 1, 'ambiguous reason job identity')
            jid = view['descriptors'][0]['id']
        require(view['upload_reasons'][str(jid)] == expected['reason'], 'wrong upload rejection/eligibility reason')
        asserted.append('reason')
        if 'reason_job_id' in expected: asserted.append('reason_job_id')
    else:
        require('reason_job_id' not in expected, 'reason_job_id lacks reason assertion')
    if 'retained_public_uploaded_bytes' in expected:
        jid = expected.get('progress_job_id')
        if jid is None:
            require(len(view['progress']) == 1, 'ambiguous progress job identity')
            jid = view['progress'][0]['job_id']
        rows = [r for r in view['progress'] if r['job_id'] == jid]
        require(len(rows) == 1, 'missing or duplicate progress for asserted job')
        require(rows[0]['uploaded_bytes'] == expected['retained_public_uploaded_bytes'], 'paused/resumed progress not retained')
        asserted.append('retained_public_uploaded_bytes')
        if 'progress_job_id' in expected: asserted.append('progress_job_id')
    else:
        require('progress_job_id' not in expected, 'progress_job_id lacks progress assertion')
    wants_action = 'accepted' in expected or 'action_error' in expected
    if wants_action: require('action' in case, 'action assertion lacks explicit action')
    if 'action' in case:
        action = copy.deepcopy(case['action']); original_action = copy.deepcopy(action)
        original_view = copy.deepcopy(view)
        try:
            normalized = validate_action(view, action)
        except PublicContractError:
            rejected = True
        else:
            rejected = False
            require(normalized == original_action, 'action validator changed legal wire action')
        require(action == original_action and view == original_view, 'validator mutated action/view')
        require(rejected == expected.get('action_error', expected.get('accepted') is False), 'unexpected action acceptance/rejection')
        if 'accepted' in expected:
            require((not rejected) == expected['accepted'], 'accepted expectation mismatch')
            asserted.append('accepted')
        if 'action_error' in expected: asserted.append('action_error')
    require(set(asserted) == set(expected), 'one or more expectations not exercised')
    return {'case': case_id, 'status': 'PASS', 'view_rejected': False,
            'asserted': sorted(asserted), 'upload_choices': view['upload_choices'],
            'location_job_order': view['location_job_order'],
            'action_tested': 'action' in case, 'physical_simulation_calls': 0}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--case', required=True)
    parser.add_argument('--fixtures', type=Path, required=True)
    args = parser.parse_args()
    try:
        result = one(args.case, args.fixtures)
    except Exception as ex:
        print(json.dumps({'case': args.case, 'status': 'FAIL',
                          'error_type': type(ex).__name__, 'error': str(ex)}, sort_keys=True))
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
