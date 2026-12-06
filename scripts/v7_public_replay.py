"""HELD offline-only interfaces for two explicitly charged public-data tasks.

No simulator/world/CF/fit creation. One C parent OR one20stream metadata pass,
never both in one run. Imported only by exact independently reviewed runner.
"""
import hashlib
import importlib
import json
import os
from pathlib import Path


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def require(ok,message):
    if not ok:raise RuntimeError(message)


def checked(root,spec,relative):
    p=Path(relative)
    require(not p.is_absolute() and '..' not in p.parts and not any('sealed' in x or 'reserved_confirmation' in x for x in p.parts),'nonpublic path')
    p=(root/p).resolve();require(p.is_relative_to(root),'outside project')
    require(relative in spec['source_inputs'] and hashlib.sha256(p.read_bytes()).hexdigest()==spec['source_inputs'][relative],'input identity '+relative)
    return p


def exclusive(path,value):
    with path.open('x') as stream:
        json.dump(value,stream,sort_keys=True,allow_nan=False);stream.write('\n');stream.flush();os.fsync(stream.fileno())
    fd=os.open(path.parent,os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)


def append(path,row):
    with path.open('a') as stream:
        stream.write(json.dumps(row,sort_keys=True,allow_nan=False)+'\n');stream.flush();os.fsync(stream.fileno())


def c_support_audit(root,spec,output):
    """Fixed paid-data audit. Public computations precede evaluator parsing.

    No registrar, target/module selector, CLI, world creation or actor-private
    argument. One-process call direction is not OS permission isolation.
    """
    import gzip
    import resource
    import time
    started_cpu,started_wall=time.process_time(),time.monotonic()
    metrics={'status':'FAILED'}
    public_phase_completed=False
    # Same unknown schema as the payload's pure failure helper, also available
    # if fixed preconditions fail before that module can be imported.
    call_accounting=dict(status='UNKNOWN_PARTIAL_ON_EARLY_FAILURE',
        whole_actor_call_attempts=None,whole_actor_preprocessing_entries=None,
        manual_baseview_builds=None,manually_scored_heads=None,
        manual_route_score_queries=None,score_numeric_comparison_items=None,
        all_internal_scalar_score_queries=None)
    try:
        parent='results/v7/raw/V7_TEACHER_FIT_02'
        recipe_path='results/v7/raw/V7_B_LABEL_FIT_02/target/private_parent_recipe.json'
        physical_path='results/v7/raw/V7_B_LABEL_FIT_02/target/parent.physical.json.gz'
        require(spec['parent_path']==parent,'fixed paid public parent only')
        require(spec['evaluator_recipe_path']==recipe_path and spec['evaluator_physical_path']==physical_path,'fixed evaluator-only files')
        fixed_inputs={'results/v7/raw/V7_TEACHER_FIT_02/receipt.json': '7f750e70b12f27dc0daa12de88f80455cab43e29b74ffd06fab837bbdd74e406', 'results/v7/raw/V7_TEACHER_FIT_02/target/provenance.json': 'db121e1fe06586e6d7ac824a3bf4526cdebebe5610e7ac245b6d09f265f3f8f3', 'results/v7/raw/V7_TEACHER_FIT_02/target/result.json': '4f06196a9d9b788b74776d595da15fee0f91e2d644513632407b9e1e4047dbc7', 'results/v7/raw/V7_TEACHER_FIT_02/target/public_stream.jsonl': 'a161832e7dcf88d0bbc14d34ab7cb20a42436d851d80df151392fca1d37db41e', 'results/v7/raw/V7_B_LABEL_FIT_02/target/private_parent_recipe.json': '53aeb84b6f8b401897725d44276acfd562475b895a04a28f79a2e87065fd93c6', 'results/v7/raw/V7_B_LABEL_FIT_02/target/parent.physical.json.gz': '634ff06c34c477244fefc0b004a1fbfa1120a1119103e57fe362cc390f974968'}
        require(all(spec['source_inputs'].get(p)==h for p,h in fixed_inputs.items()),'fixed paid input seals')
        required_sources=('scripts/v7_teacher_data.py','scripts/v7_c_support_audit.py','methods/v7_c_support_eft.py',
            'methods/v7_route_c.py','baselines/v6_policies.py','methods/v6_features.py',
            'baselines/v5_simple_controls.py','simulator/v7_public_api.py',
            'simulator/v7_platform/actor_only_baseline.py','simulator/v7_platform/public_bridge.py',
            'simulator/v7_platform/clock_config.py','simulator/v7_platform/stepping.py',
            'simulator/v5_kernel.py','simulator/v7_application_workload.py')
        require(all(p in spec['source_inputs'] for p in required_sources),'full C dependency seal')
        require(spec['source_inputs']['scripts/v7_c_support_audit.py']=='72a999ca855e18e935a2939eb18486101e3dbe5a6c5680e420899e3d17ceedc5','fixed audit bytes')
        require(spec['source_inputs']['methods/v7_c_support_eft.py']=='f02de38dda2f2aa003a427798953c0b7165f6049804914ddfaca49dbf8fb3c75','fixed actor bytes')
        reference=spec['canonical_publichash_audit_reference']
        require(isinstance(reference,dict) and set(reference)=={'path','sha256'},'canonical publichash reference unresolved')
        require(reference['path'].startswith('research/v7/') and reference['path'].endswith(('.md','.json')),'audit reference namespace')
        require(spec['source_inputs'].get(reference['path'])==reference['sha256'],'audit reference seal')
        checked(root,spec,reference['path'])  # source review must establish its actual coverage
        receipt=json.loads(checked(root,spec,parent+'/receipt.json').read_text())
        provenance=json.loads(checked(root,spec,parent+'/target/provenance.json').read_text())
        result=json.loads(checked(root,spec,parent+'/target/result.json').read_text())
        require(receipt['run_id']=='V7_TEACHER_FIT_02' and receipt['status']=='SUCCEEDED','paid parent receipt')
        require(result['status']=='COMPLETE' and result['completed_parent_episode'] is True and result['required_jobs']==200 and result['upload_heads']==145,'paid parent completion/count')
        require((provenance['run_id'],provenance['application'],provenance['rho'],provenance['environment_seed'],provenance['split'],provenance['parent_group'],provenance['teacher'],provenance['clock'])==
            ('V7_TEACHER_FIT_02','MOBILENET',.6,4459031696940688,'training','fitting','AVG_EFT/M0_COMMON','FIXED_5MS'),'paid public provenance')
        # Frozen collector lineage identifier is distinct from source-file SHA256.
        require(provenance['generator_source_sha256']==spec['generator_lineage_sha256']=='dcd9f9f312627738b878b6ceaaec173741d38ce96358e37b9cc03848cf9906a8','generator lineage identity')
        with checked(root,spec,parent+'/target/public_stream.jsonl').open() as stream:
            rows=[json.loads(line) for line in stream]
        require(len(rows)==145,'fixed paid row count')
        # teacher_action/provenance/seed/private values stay evaluator-side.
        public_rows=[{k:row[k] for k in ('invocation_ordinal','public_sha256','public')} for row in rows]
        payload=importlib.import_module('scripts.v7_c_support_audit')
        call_accounting=payload.failure_call_accounting()
        public_evidence,records=payload.audit_public_payload(public_rows)
        call_accounting=public_evidence['actual_call_accounting']
        public_phase_completed=True
        exclusive(output/'c_support_public_evidence.json',public_evidence)
        # Only now parse private truth; never pass it into public helpers/actors.
        recipe=json.loads(checked(root,spec,recipe_path).read_text())
        with gzip.open(checked(root,spec,physical_path),'rt') as stream:
            physical=json.load(stream)
        coverage=payload.evaluator_coverage(rows,records,recipe,physical)
        checks={'public_fixture_assertions':'COMPLETED_NO_BLANKET_ALL_PASS',
            'empty_location_fixture':'CHECKED' if public_evidence['empty_fixture_available'] else 'NOT_AVAILABLE',
            'static_phase':'CHECKED',
            'credit_wire':'AMBIGUOUS' if coverage['credit_wire_ambiguous'] else 'WIRE_BOUND_CHECKED',
            'NaN_minus_inf_plus_inf_score_faults':'NOT_IMPLEMENTED',
            'virtual_commit_and_finish_fault_injection':'NOT_IMPLEMENTED',
            'whole_actor_FIFO_and_changed_duplicate_faults':'NOT_IMPLEMENTED',
            'partial_support_non_tie_ranking_witness':'NOT_IMPLEMENTED',
            'total_whole_actor_and_manual_view_call_accounting':'REPORTED_COMPLETED_BRANCH_COUNTS',
            'all_internal_scalar_score_queries':'NOT_INSTRUMENTED_UNKNOWN',
            'actual_physical_latency_and_J':'NOT_TESTED_DATA_ONLY'}
        metrics['status']='COMPLETE'
        return dict(public_evidence=public_evidence,coverage=coverage,check_status=checks,
            actual_call_accounting=call_accounting,
            rows_processed=len(rows),interval_records=len(records),
            canonical_publichash_audit_reference=reference,affected_gate_closed=False,
            actor_private_input=False,OS_permission_isolation=False,
            scientific_status='INCONCLUSIVE',efficacy=False,
            scope='fixed paid public fixtures followed by evaluator-only trace matching/coverage; missing fixtures stay open')
    finally:
        metrics.update(process_cpu_seconds=time.process_time()-started_cpu,
            wall_seconds=time.monotonic()-started_wall,
            peak_rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            peak_rss_units='KiB on required Linux runtime',
            measurement_scope='whole helper including public fixtures and evaluator; runner wait4 remains authoritative, do not double count')
        exclusive(output/'c_support_audit_resources.json',metrics)
        exclusive(output/'c_support_call_accounting.json',dict(
            public_phase_completed=public_phase_completed,accounting=call_accounting,
            scope='completed public counts retained even if evaluator later fails; early partial counts unknown'))


def run_one(*,root,spec,output,permit):
    root,output=Path(root).resolve(),Path(output)
    require(permit.get('launch_gate') is True and spec.get('launch_authorized') is True,'held')
    require(permit['spec_identity']==digest(spec) and permit['run_id']==spec['run_id'],'exact run/spec')
    require((spec['phase'],spec['operation'],spec['ordinary_units'],spec['training_starts'],spec['counterfactual_branches'],spec['max_learning_related_steps'])==('V7','public_replay',1,0,0,0),'oneofflineordinary')
    require(spec['mode'] in ('C_HISTORY_REPLAY','B_SAMPLING_PLAN','C_SUPPORT_AUDIT'),'finite mode whitelist')
    require(digest(spec['source_inputs'])==spec['source_sha256'],'dependency identity')
    for relative in spec['source_inputs']:
        if spec['mode']=='C_SUPPORT_AUDIT' and relative in (
            'results/v7/raw/V7_B_LABEL_FIT_02/target/private_parent_recipe.json',
            'results/v7/raw/V7_B_LABEL_FIT_02/target/parent.physical.json.gz'):
            continue  # evaluator phase checks them after all public fixtures
        checked(root,spec,relative)
    require(not output.exists(),'fresh output');output.mkdir(parents=True)
    journal=output/'registration_progress.jsonl'
    append(journal,dict(event='REGISTER',kind='offline_public_processing',mode=spec['mode'],ordinary_units=1,physical_worlds_created=0))
    status='FAILED';error=None;evidence=None;scientific='INCONCLUSIVE';rows=0
    try:
        if spec['mode']=='C_HISTORY_REPLAY':
            require('methods/v7_route_c.py' in spec['source_inputs'],'C source unsealed')
            C=importlib.import_module('methods.v7_route_c')
            parent=spec['parent_path'];directory=(root/parent).resolve()
            require(directory.parent==root/'results/v7/raw','onepaidparentnamespace')
            receipt=json.loads(checked(root,spec,parent+'/receipt.json').read_text())
            provenance=json.loads(checked(root,spec,parent+'/target/provenance.json').read_text())
            result=json.loads(checked(root,spec,parent+'/target/result.json').read_text())
            require(receipt['status']=='SUCCEEDED' and result['status']=='COMPLETE' and result['completed_parent_episode'] and result['required_jobs']==200,'parentnotcomplete')
            require(provenance['teacher']=='AVG_EFT/M0_COMMON' and provenance['clock']=='FIXED_5MS','teacherclock')
            require(provenance['parent_group'] in ('fitting','heldout_signal') and provenance['split']=='training','explicitexistingpublicparent')
            replay=C.PublicTemporalReplay();contradiction=None
            with checked(root,spec,parent+'/target/public_stream.jsonl').open() as stream:
                for line in stream:
                    row=json.loads(line)
                    require(row['invocation_ordinal']==rows+1 and row['public_sha256']==digest(row['public']),'publicrowintegrity')
                    try:diagnostics=replay.ingest(row['public'])
                    except C.Contradiction as exc:
                        contradiction=dict(invocation_ordinal=rows+1,public_sha256=row['public_sha256'],reason=str(exc))
                        exclusive(output/'public_model_contradiction.json',contradiction);break
                    rows+=1;append(output/'history_diagnostics.jsonl',diagnostics)
            if contradiction is None:require(rows==result['upload_heads'],'completepublicstreamrows')
            evidence=dict(parent_run_id=receipt['run_id'],rows_processed=rows,contraction_invocations=replay.contractions,
                public_model_contradiction=contradiction,decision_witness=None,coverage=None,
                scope='public feasibility intervals/prequential counter prediction only; no actor/ranking/net flow-time claim')
        elif spec['mode']=='C_SUPPORT_AUDIT':
            evidence=c_support_audit(root,spec,output)
            rows=evidence['rows_processed']
        else:
            require('scripts/v7_b_sampling.py' in spec['source_inputs'],'sampler source unsealed')
            sampler=importlib.import_module('scripts.v7_b_sampling')
            author_spec=dict(operation='b_public_sampling_plan',sampling_seed=spec['sampling_seed'],
                launch_authorized=True,inputs_sha256=spec['source_inputs'],parents=spec['parents'])
            require(len(spec['parents'])==20,'one frozen20stream processing task')
            exclusive(output/'called_sampling_spec.json',author_spec)
            index=sampler.prepare(root=root,spec=author_spec,output=output/'plans',
                permit=dict(processing_gate=True,spec_identity=digest(author_spec)))
            evidence=dict(plans=len(index),physical_worlds_created=0,counterfactual_branches_created=0,
                manifest='plans/manifest.json',scope='public-only sampling plans; no clone or label-value evidence')
        exclusive(output/'offline_evidence.json',evidence);status='COMPLETE'
    except BaseException as exc:error=dict(type=type(exc).__name__,message=str(exc));raise
    finally:
        append(journal,dict(event='FINAL',status=status,learning_related_steps=0))
        exclusive(output/'runner_summary.json',dict(status=status,error=error,scientific_status=scientific,
            scientific_INCONCLUSIVE=True,model_available=False,deployment_allowed=False,mode=spec['mode'],evidence=evidence,
            environment_steps=0,learning_related_steps=0,location_actions=0,upload_heads=0,upload_proposals=0,no_action_advances=0,
            ordinary_units=1,training_starts=0,physical_worlds_created=0,counterfactual_branches_created=0,
            optimizer_updates=0,scope='one charged offline replay/metadata processing; recorded rows are not new physical interactions'))
    return evidence


if __name__=='__main__':raise SystemExit('HELD: exact public_replay runner only')
