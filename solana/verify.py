"""Offline transcript consistency and packet layout only."""
import json
from pathlib import Path
from svm_packets import packets
if not __debug__:
    raise RuntimeError('Assertions required')
for rev,count,negative in [(4,197,3),(5,245,12)]:
    a=json.loads(Path('data/agave%d.json'%rev).read_text())
    steps=a['steps']
    assert a['engine']=='Agave' and a['finalized'] and not a['production']
    assert a['receiptCount']==count==len(steps)+a['tokenSetup']
    indices=[x['index'] for x in steps]
    assert indices==sorted(set(indices)) and 0<=min(indices)<=max(indices)<count
    denied=[x['step'] for x in steps if x['code'] is not None]
    assert denied==a['controls'] and len(denied)==negative
    print('QA/%d'%rev,count,'receipts',len(denied),'rejections')
    if rev==4:
        assert a['lateHeldLamports']==2222 and not a['oldSourceWithoutActive']
assert a['version']=='4.4.2' and a['oldSourceWithoutActive']
assert a['recipientLamports']==9333 and a['lateHeldLamports']==0 and a['spl']==[0,0,900]
assert [s['generation'] for s in a['coldScans']]==[0,0,1]
errors={s['step']:s['code'] for s in steps if s['code'] is not None}
assert errors['redirect-token']==68 and errors['wrong-proof']==65 and errors['redirect']==67
labels=[x['step'] for x in steps]
for name in ['first','second','third']:
    assert errors[name+'/missing-successor']==errors[name+'/retired']==67
    assert labels.index(name+'/missing-successor')<labels.index(name+'/phase22')<labels.index(name+'/retired')
order=['interrupt','interrupt/abort','first/open','migrate/open','second/open','wrong-proof/cancel','late/open','route-token/open','third/open','withdraw/open']
assert [labels.index(x) for x in order]==sorted(labels.index(x) for x in order)
for offset in (0,1952):
    payload=bytes(i%251 for i in range(5261))
    first,middle,last=packets(offset,payload)
    for group in [first,*middle,last]:
        for part in group:
            assert part[0]==101 and int.from_bytes(part[1:3],'little')==offset
            assert len(part)<=703 and part[3:]==payload[offset:offset+len(part)-3]
            offset+=len(part)-3
    assert offset==5261
print('PASS one-hop transcript and phase 101 packet reconstruction')
