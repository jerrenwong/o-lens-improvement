"""Digest health per judging (from results.json extras.summary): parts unsummarized, partial items."""
import json
from fr_load import *
out = {}
for fam in ['model_multihop', 'introspection']:
    for a in ['J++', 'A4', 'P1', 'A1']:
        for j in ARMS[a]:
            s = json.load(open(f'{B}/{j}/{fam}/results.json'))['numbers']['extras']['summary']
            out[f'{fam}|{j}'] = {k: s.get(k) for k in ('n_digest_parts', 'n_parts_unsummarized', 'n_items_partial', 'n_items_unsummarized', 'n_evidence_dropped')}
            print(fam, j, out[f'{fam}|{j}'])
json.dump(out, open(ROOT + '/.hf27/w27p/fr/digest_health.json', 'w'), indent=1)
