import hashlib, pathlib, sys
root=pathlib.Path(__file__).resolve().parent
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
files={p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and p.name!='SHA256SUMS'}
expected={row[66:]:row[:64] for row in (root/'SHA256SUMS').read_text().splitlines()}
errors=set(expected)^set(files)
errors.update(n for n in files.keys() & expected.keys() if digest(files[n])!=expected[n])
if errors:sys.exit("Unexpected, missing or changed files "+str(sorted(errors)))
print("Verified",len(files),"files")
