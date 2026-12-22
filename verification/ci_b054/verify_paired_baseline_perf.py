#!/usr/bin/env python3
"""Fail-closed paired PERF comparison against an explicitly authorized ancestor baseline."""
from __future__ import annotations
import argparse, csv, hashlib, json, math, re, subprocess
from pathlib import Path

MODES=("linear_no_accel","linear_accel","bytecode_no_accel","bytecode_accel")
CASES=("classic.collatz","classic.crc","classic.fib_rec","classic.fib_rec_count","classic.isort","classic.matmul","classic.sieve","classic.structs","classic.tri")
SHA40=re.compile(r"^[0-9a-f]{40}$")
SHA256=re.compile(r"^[0-9a-f]{64}$")

class EvidenceError(ValueError): pass
def digest(p):
 h=hashlib.sha256()
 with Path(p).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""): h.update(b)
 return h.hexdigest()
def load(p):
 try: x=json.loads(Path(p).read_text(encoding="utf-8"))
 except Exception as e: raise EvidenceError(f"cannot read {p}: {e}")
 if not isinstance(x.get("columns"),list) or not set(MODES).issubset(x["columns"]): raise EvidenceError(f"{p}: missing canonical modes")
 rows=x.get("cases")
 if not isinstance(rows,list): raise EvidenceError(f"{p}: cases missing")
 d={}
 for row in rows:
  if not isinstance(row,dict) or not isinstance(row.get("id"),str) or row["id"] in d: raise EvidenceError(f"{p}: malformed/duplicate case")
  d[row["id"]]=row
 if set(d)!=set(CASES): raise EvidenceError(f"{p}: canonical case-set mismatch")
 for case in CASES:
  row=d[case]
  if row.get("status")!="OK" or not isinstance(row.get("times"),dict): raise EvidenceError(f"{p}: {case} not OK")
  for mode in MODES:
   v=row["times"].get(mode)
   if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<=0: raise EvidenceError(f"{p}: invalid {case}/{mode}")
 return d
def main():
 ap=argparse.ArgumentParser()
 for n in ("baseline-sha","candidate-sha","immediate-parent-sha","baseline-json","candidate-json","metadata","manifest","runner","repo","report-json","report-csv"): ap.add_argument("--"+n,required=True)
 ap.add_argument("--threshold-pct",type=float,default=5.0)
 a=ap.parse_args()
 try:
  for n in ("baseline_sha","candidate_sha","immediate_parent_sha"):
   if not SHA40.fullmatch(getattr(a,n)): raise EvidenceError(f"invalid {n}")
  if a.baseline_sha==a.candidate_sha: raise EvidenceError("baseline equals candidate")
  actual_parent=subprocess.run(["git","-C",a.repo,"rev-parse",f"{a.candidate_sha}^"],check=True,capture_output=True,text=True).stdout.strip()
  if actual_parent!=a.immediate_parent_sha: raise EvidenceError("candidate immediate-parent mismatch")
  subprocess.run(["git","-C",a.repo,"merge-base","--is-ancestor",a.baseline_sha,a.candidate_sha],check=True,capture_output=True)
  m=json.loads(Path(a.metadata).read_text(encoding="utf-8"))
  if m.get("schema_version")!=1 or m.get("baseline_sha")!=a.baseline_sha or m.get("candidate_sha")!=a.candidate_sha or m.get("immediate_parent_sha")!=a.immediate_parent_sha: raise EvidenceError("metadata SHA identity mismatch")
  if digest(a.baseline_json)!=m.get("baseline_results_sha256") or digest(a.candidate_json)!=m.get("candidate_results_sha256"): raise EvidenceError("result JSON digest mismatch")
  env=m.get("executions")
  if not isinstance(env,dict) or not isinstance(env.get("baseline"),dict) or not isinstance(env.get("candidate"),dict): raise EvidenceError("execution metadata missing")
  fields=("runner_id","runner_os","compiler","compiler_version","build_flags","runs","warmups","timeout_seconds","manifest_sha256","runner_sha","no_memo","fallback_disabled","tree_enabled")
  b,c=env["baseline"],env["candidate"]
  for label,r in (("baseline",b),("candidate",c)):
   if any(k not in r for k in fields): raise EvidenceError(f"{label} metadata incomplete")
   if r["runs"]<5 or r["warmups"]<1 or r["timeout_seconds"]<=0: raise EvidenceError(f"{label} repetitions/timeout insufficient")
   if r["no_memo"] is not True or r["fallback_disabled"] is not True or r["tree_enabled"] is not False: raise EvidenceError(f"{label} PERF profile invalid")
   if not SHA256.fullmatch(str(r["manifest_sha256"])) or not SHA40.fullmatch(str(r["runner_sha"])): raise EvidenceError(f"{label} manifest/runner digest invalid")
  if any(b[k]!=c[k] for k in fields): raise EvidenceError("baseline and candidate environments differ")
  if b["manifest_sha256"]!=digest(a.manifest): raise EvidenceError("manifest digest mismatch")
  actual_runner=subprocess.run(["git","-C",a.repo,"hash-object",a.runner],check=True,capture_output=True,text=True).stdout.strip()
  if b["runner_sha"]!=actual_runner: raise EvidenceError("runner blob digest mismatch")
  br,cr=load(a.baseline_json),load(a.candidate_json)
  cells=[]; failures=[]
  for case in CASES:
   for mode in MODES:
    x=float(br[case]["times"][mode]); y=float(cr[case]["times"][mode]); delta=(y-x)/x*100.0
    item={"case":case,"mode":mode,"baseline_ms":x*1000.0,"candidate_ms":y*1000.0,"delta_pct":delta}
    cells.append(item)
    if delta>a.threshold_pct+1e-9: failures.append(item)
  report={"schema_version":1,"status":"FAIL" if failures else "PASS","threshold_pct":a.threshold_pct,"baseline_sha":a.baseline_sha,"immediate_parent_sha":a.immediate_parent_sha,"candidate_sha":a.candidate_sha,"baseline_results_sha256":digest(a.baseline_json),"candidate_results_sha256":digest(a.candidate_json),"manifest_sha256":digest(a.manifest),"cells":cells,"regressions_over_threshold":failures}
  Path(a.report_json).write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
  with Path(a.report_csv).open("w",newline="",encoding="utf-8") as f:
   w=csv.DictWriter(f,fieldnames=("case","mode","baseline_ms","candidate_ms","delta_pct"));w.writeheader();w.writerows(cells)
  print(f"PAIRED_PERF_{report['status']} cells={len(cells)} regressions={len(failures)} baseline={a.baseline_sha}")
  return 1 if failures else 0
 except (EvidenceError,OSError,json.JSONDecodeError,subprocess.CalledProcessError,TypeError) as e:
  print(f"PAIRED_PERF_BLOCKED: {e}")
  return 2
if __name__=="__main__": raise SystemExit(main())
