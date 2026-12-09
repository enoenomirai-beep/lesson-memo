# フォームが変わったときに schema.js を作り直す。
# 使い方: フォームのページ(viewform)の HTML を保存し、
#   python -X utf8 tools/gen_schema.py form.html > schema.js
# 質問の数や順番が変わった場合は keys と index.html 側の項目も直す必要がある。
import sys, re, json, hashlib
html = open(sys.argv[1], encoding='utf-8').read()
m = re.search(r'FB_PUBLIC_LOAD_DATA_ = (.*?);</script>', html, re.S)
data = json.loads(m.group(1))
T = {0:'text',1:'text',2:'radio',3:'radio',4:'checkbox'}
keys = ['teacher','student','grade','subjects','test','materials','unit','section','prepRev','level','taught','attitude','approach','concern','minus','plus','homework']
out = []
items = [it for it in data[1][1] if it[4]]
assert len(items) == len(keys), len(items)
for k, it in zip(keys, items):
    q = it[4][0]
    opts = [o[0] for o in (q[1] or [])]
    has_other = '' in opts
    opts = [o for o in opts if o != '']
    out.append({'key': k, 'id': q[0], 'type': T[it[3]], 'options': opts, 'other': has_other})
fid = re.search(r'/forms/d/e/([\w-]+)/', html).group(1)
print('const FORM_HASH = ' + json.dumps(hashlib.sha256(fid.encode()).hexdigest()) + ';')
print('const SCHEMA = ' + json.dumps(out, ensure_ascii=False, separators=(",",":")) + ';')
