from pathlib import Path
import json, gzip, hashlib
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'publication/V6_RUNTIME_ARCHIVE.json').read_text())
for entry in manifest['records']:
    src=root/entry['published_path']; dest=root/entry['original_path']
    if dest.exists():
        assert hashlib.sha256(dest.read_bytes()).hexdigest()==entry['original_sha256'],str(dest)
        continue
    assert hashlib.sha256(src.read_bytes()).hexdigest()==entry['compressed_sha256']
    data=gzip.decompress(src.read_bytes())
    assert len(data)==entry['original_bytes']
    assert hashlib.sha256(data).hexdigest()==entry['original_sha256']
    with dest.open('xb') as output: output.write(data)
    print('Restored verified log:',entry['original_path'])
