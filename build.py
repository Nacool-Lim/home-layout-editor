from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
s=(p/'src/head.html').read_text(encoding='utf8')+'<script>\n'+(p/'src/editor-v4.js').read_text(encoding='utf8').replace('__DATA__',(p/'src/data-v4.json').read_text(encoding='utf8'))+'\n</script></html>'
b=s.replace('\r\n','\n').replace('\n','\r\n').encode('utf8')
expected=json.loads((p/'version.json').read_text(encoding='utf8'))['sha256']
assert hashlib.sha256(b).hexdigest()==expected, 'Frozen release hash mismatch'
(p/'index.html').write_bytes(b)
print('Build verified: v4.0.0')
