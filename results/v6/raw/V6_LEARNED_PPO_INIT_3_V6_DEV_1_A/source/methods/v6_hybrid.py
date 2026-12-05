"""Frozen selected-route prediction inside the shared V6 location/radio rule.

Source only until exact external gates. This is a predictor substitution, not
a new optimization/originality claim. No simulator, fitting, reward, evaluator,
future realization or teacher dependency is available to this policy.
"""
import math

from methods.v6_features import (FeatureBuilder, ROUTE_FEATURE_DIM,
                                 ROUTE_FEATURE_SCHEMA_HASH, FEATURE_SCHEMA_HASH)


class HybridPolicy:
    """One frozen predictor and one fresh public FeatureBuilder per episode.

    Every model type uses identical deterministic masked four-route argmin,
    virtual reservations, oldest-first full batch and DecisionView.finish().
    Counterfactual predictions are extrapolations from chosen-route labels;
    feasibility is a physical action mask, not a learned confidence guarantee.
    """
    def __init__(self, predictor, feature_builder=None):
        if not callable(getattr(predictor, 'predict', None)):
            raise TypeError('frozen predictor must expose predict')
        self.predictor = predictor
        self.features = FeatureBuilder() if feature_builder is None else feature_builder
        if not callable(getattr(self.features, 'begin', None)):
            raise TypeError('FeatureBuilder.begin is required')
        self.invocations = 0
        self.heads = 0
        self.prediction_calls = 0
        self.prediction_rows = 0
        self.last_batch = []
        self.last_scores = []
        self.last_radio = None

    def __call__(self, observation):
        view = self.features.begin(observation)
        self.last_scores = []
        while not view.done:
            head = view.current()
            rows, mask = head['route_features'], head['mask']
            if len(rows) != 4 or len(mask) != 4 or any(len(r) != ROUTE_FEATURE_DIM for r in rows):
                raise ValueError('exact four by 24 public route matrix required')
            # All four rows are public and evaluated together. Only mask-legal
            # scores enter argmin; smallest destination breaks exact ties.
            values = self.predictor.predict(rows, schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
                                            destinations=[0, 1, 2, 3])
            self.prediction_calls += 1
            self.prediction_rows += len(rows)
            if len(values) != 4 or any(not math.isfinite(float(v)) or float(v) < 0 for v in values):
                raise ValueError('four finite nonnegative duration predictions required')
            choices = [(float(values[d]), d) for d in range(4) if mask[d]]
            if not choices:
                raise ValueError('no legal destination')
            destination = min(choices)[1]
            self.last_scores.append(dict(job_id=head['job_id'],
                scores_ms=[float(v) for v in values], mask=list(mask), destination=destination))
            view.virtual_commit(head['job_id'], destination)
        action = view.finish()
        self.last_batch = view.head_records
        self.last_radio = view.radio_summary
        self.invocations += 1
        self.heads += len(self.last_batch)
        return action

    def evidence(self):
        manifest = getattr(self.predictor, 'manifest', {})
        return dict(family='HYBRID_FROZEN_ROUTE_EFT',
            predictor_type=manifest.get('config', {}).get('model'),
            feature_schema_hash=FEATURE_SCHEMA_HASH,
            route_feature_schema_hash=ROUTE_FEATURE_SCHEMA_HASH,
            invocations=self.invocations, location_heads=self.heads,
            prediction_calls=self.prediction_calls, prediction_rows=self.prediction_rows,
            full_batch=True, same_common_radio=True, deterministic_ties='lowest destination',
            feature_builder=self.features.evidence(), frozen_within_episode=True,
            inference_wall_seconds=getattr(self.predictor, 'inference_wall_seconds', None),
            inference_cpu_seconds=getattr(self.predictor, 'inference_cpu_seconds', None),
            limitations=['chosen-route labels depend on behavior and subsequent contention',
                'unselected routes have no observed counterfactual label',
                'completed-only fitting can induce censoring/survivor bias',
                'action coverage and deployment distribution shift bound reliability',
                'mask checks feasibility, not forecast accuracy or deadline reliability',
                'same scalar common-radio approximation as all V6 controls'])
