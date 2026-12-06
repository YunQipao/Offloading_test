"""PROPOSED compatibility wrapper; frozen generator remains untouched."""
import copy
import hashlib
import json

def _hash(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def with_clock(config, cost_regime='FIXED_5MS'):
    if cost_regime not in ('FIXED_5MS','ACTUAL_WALL'): raise ValueError('clock')
    cfg = copy.deepcopy(config)
    if cost_regime == 'FIXED_5MS': return cfg  # no regeneration or rehash
    law = cfg['public_model']
    if law['v6_cost_regime'] != 'FIXED_5MS': raise ValueError('expected frozen fixed source')
    law['v6_cost_regime'] = 'ACTUAL_WALL'
    law['declared_controller_cost_regime'] = 'ACTUAL_WALL'
    law['fixed_reference_stage_budgets_ms'] = [None,0]
    law.pop('v6_law_sha256'); law.pop('v7_model_sha256')
    law['v7_model_sha256'] = _hash(law)
    law['v6_law_sha256'] = _hash(law)
    cfg.update(v6_law_sha256=law['v6_law_sha256'],v7_model_sha256=law['v7_model_sha256'],
               fixed_decision_latency_ms=None,fixed_late_validation_latency_ms=0)
    return cfg
