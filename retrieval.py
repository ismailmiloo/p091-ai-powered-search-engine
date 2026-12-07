"""Owned SQLite FTS5 lexical baseline. No model, network, or external actions."""
import sqlite3,json,re,hashlib

def digest(text): return hashlib.sha256(text.encode('utf-8')).hexdigest()
def tokens(text): return re.findall(r'[a-z0-9]+',text.lower())

class Store:
    def __init__(self,documents,path=':memory:'):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.executescript('CREATE TABLE IF NOT EXISTS docs(id TEXT,version INTEGER,text TEXT,sha256 TEXT,acl TEXT,active INTEGER,PRIMARY KEY(id,version));')
        for d in documents:
            self.db.execute('INSERT OR IGNORE INTO docs VALUES(?,?,?,?,?,?)',(d['id'],d['version'],d['text'],digest(d['text']),json.dumps(d['acl']),int(d.get('active',True))))
        self.db.commit()
    def __enter__(self): return self
    def __exit__(self,*exc): self.db.close()
    def search(self,query,principal,k=5):
        if type(k) is not int or not 1<=k<=10: raise ValueError('bounded top-k required')
        # Unauthorized and revoked records never enter the retrieval index or ranker.
        rows=[dict(r) for r in self.db.execute('SELECT * FROM docs WHERE active=1 ORDER BY id') if principal in json.loads(r['acl'])]
        self.db.execute('DROP TABLE IF EXISTS temp.allowed')
        self.db.execute('CREATE VIRTUAL TABLE temp.allowed USING fts5(id UNINDEXED, version UNINDEXED, text)')
        self.db.executemany('INSERT INTO allowed VALUES(?,?,?)',[(r['id'],r['version'],r['text']) for r in rows])
        terms=list(dict.fromkeys(tokens(query)))[:24]
        if not terms:return []
        match=' OR '.join('"'+t+'"' for t in terms)
        ranked=self.db.execute('SELECT id,version,bm25(allowed) AS score FROM allowed WHERE allowed MATCH ? ORDER BY score,id LIMIT ?',(match,k)).fetchall()
        by_key={(r['id'],r['version']):r for r in rows}
        return [dict(by_key[(r['id'],r['version'])],score=r['score']) for r in ranked]
