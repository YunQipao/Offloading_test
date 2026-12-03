"""One accounting function for inspection, preflight and reports. No experiment execution."""
import hashlib,json,datetime as dt,math

def canonical_hash(value):
 return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def account(rows,reconciliations,extra_cpu=0):
 if len(reconciliations)>1:raise ValueError('Multiple capacity envelopes require separate review')
 if not math.isfinite(extra_cpu) or extra_cpu<0:raise ValueError('Invalid extraCPU')
 latest={r['run_id']:r for r in rows}; recs={r['target_run_id']:r for r in reconciliations}
 covered={};unresolved=[];measured=0.;charge=float(extra_cpu)
 for target,recon in recs.items():
  if target not in latest:raise ValueError('Reconciliation targets missing run')
  if canonical_hash(latest[target])!=recon['original_record_canonical_sha256']:raise ValueError('Reconciliation source changed')
  if recon['status']!='APPROVED_CAPACITY_ENVELOPE':raise ValueError('Unapproved reconciliation')
  if recon['upper_bound_cpu_seconds']!=recon['duration_seconds']*recon['max_logical_cpus']:raise ValueError('Invalid capacity arithmetic')
  start=dt.datetime.fromisoformat(recon['window_start_utc'].replace('Z','+00:00'))
  end=dt.datetime.fromisoformat(recon['window_end_utc'].replace('Z','+00:00'))
  if (end-start).total_seconds()!=recon['duration_seconds']:raise ValueError('Envelope duration mismatch')
  if not all(math.isfinite(recon[k]) for k in ['duration_seconds','upper_bound_cpu_seconds','max_logical_cpus']):raise ValueError('Nonfinite envelope')
  if recon['duration_seconds']<=0 or recon['upper_bound_cpu_seconds']<=0:raise ValueError('Invalid envelope')
  for run in recon['covered_measured_run_ids']:
   if run not in latest or run in covered or run==target:raise ValueError('Invalid/overlapping coverage')
   begin=dt.datetime.fromisoformat(latest[run]['started_at'].replace('Z','+00:00'))
   finish=dt.datetime.fromisoformat(latest[run]['ended_at'].replace('Z','+00:00'))
   if not start<=begin<=finish<=end:raise ValueError('Measurement lies outside envelope')
   covered[run]=target
 for run,r in latest.items():
  cpu=r.get('resources',{}).get('cpu_seconds')
  if cpu is not None:
   if not math.isfinite(cpu) or cpu<0:raise ValueError('Negative measuredCPU')
   measured+=cpu
  if run in recs:
   charge+=recs[run]['upper_bound_cpu_seconds']
  elif run in covered:
   if cpu is None:raise ValueError('Covered measured run lacks measurement')
  elif cpu is None:unresolved.append(run)
  else:charge+=cpu
 return {'registered_attempts':len(latest),'controlled_launches':sum(r.get('kind')!='infrastructure_preparation' for r in latest.values()),'experiment_run_units':sum(r.get('budget_run_units',1) for r in latest.values()),'measured_cpu_seconds':measured,'capacity_envelope_cpu_seconds':sum(r['upper_bound_cpu_seconds'] for r in recs.values()),'accounted_cpu_seconds':charge,'extra_recorded_analysis_cpu_seconds':extra_cpu,'unknown_actual_cpu_ids':[k for k,v in latest.items() if v.get('resources',{}).get('cpu_seconds') is None],'unreconciled_unknown_cpu_ids':unresolved,'covered_measured_runs':covered,'unreconciled_started':[r for r in latest.values() if r['status']=='STARTED']}
