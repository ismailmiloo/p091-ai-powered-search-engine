"""Synthetic frozen-fixture characterization, not independent quality scores."""
import json, math, time, unittest
from pathlib import Path
from retrieval import Store
class SearchMetricsContract(unittest.TestCase):
    def test_original_frozen_recall_ndcg_latency_and_acl_thresholds(self):
        data=json.loads((Path(__file__).parent/'corpus.json').read_text())
        recalls=[]; ndcgs=[]; durations=[]
        with Store(data['documents']) as store:
            for case in data['holdout']:
                start=time.perf_counter()
                results=store.search(case['query'],'public',10)
                durations.append((time.perf_counter()-start)*1000)
                ids=[row['id'] for row in results]; expected=case['expected']
                self.assertNotIn('secret',ids); self.assertNotIn('revoked',ids)
                if expected:
                    recalls.append(len(set(ids[:5]) & set(expected))/len(expected))
                    dcg=sum(1/math.log2(rank+2) for rank,id in enumerate(ids[:10]) if id in expected)
                    ideal=sum(1/math.log2(rank+2) for rank in range(min(10,len(expected))))
                    ndcgs.append(dcg/ideal)
                else:
                    self.assertEqual(ids,[])
            for invalid in [0,11,True,1.5]:
                with self.assertRaises(ValueError):store.search('refund','public',invalid)
        thresholds=data['thresholds']
        self.assertGreaterEqual(sum(recalls)/len(recalls),thresholds['recall_at_5_min'])
        self.assertGreaterEqual(sum(ndcgs)/len(ndcgs),thresholds['ndcg_at_10_min'])
        self.assertLessEqual(sorted(durations)[math.ceil(.95*len(durations))-1],thresholds['p95_ms_max'])
        print(json.dumps({'scope':'retained synthetic fixture revalidation only','recall_at_5':sum(recalls)/len(recalls),'ndcg_at_10':sum(ndcgs)/len(ndcgs),'p95_ms':sorted(durations)[math.ceil(.95*len(durations))-1]}))
