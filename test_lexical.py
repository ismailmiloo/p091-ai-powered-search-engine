import unittest,json
from pathlib import Path

class LexicalContract(unittest.TestCase):
    def test_frozen_queries_retrieve_expected_owned_records(self):
        import retrieval
        data=json.loads((Path(__file__).parent/'corpus.json').read_text())
        with retrieval.Store(data['documents']) as store:
            for q in data['holdout']:
                result=store.search(q['query'],'public',5)
                self.assertEqual([x['id'] for x in result][:1],q['expected'][:1])

if __name__=='__main__': unittest.main(verbosity=2)
