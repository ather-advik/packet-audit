import json
from datetime import datetime

def audit(lines):
 findings=[];seen=set();prev=None;count=0
 for no,line in enumerate(lines,1):
  try: row=json.loads(line);seq=row['sequence'];stamp=datetime.fromisoformat(row['timestamp'].replace('Z','+00:00'))
  except Exception as e: findings.append({'line':no,'kind':'invalid_record','detail':str(e)});continue
  if not isinstance(seq,int) or seq<0: findings.append({'line':no,'kind':'invalid_sequence'});continue
  count+=1
  if seq in seen: findings.append({'line':no,'kind':'duplicate_sequence','sequence':seq})
  if prev is not None and seq>prev+1: findings.append({'line':no,'kind':'sequence_gap','missing':seq-prev-1})
  if prev is not None and seq<prev: findings.append({'line':no,'kind':'sequence_regression','from':prev,'to':seq})
  seen.add(seq);prev=seq
 return {'valid_records':count,'findings':findings}
