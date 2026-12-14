"""Reconcile the published observations without connecting to a node."""
import json
from pathlib import Path
if not __debug__:
    raise RuntimeError('Assertions required')
def load(name):
    x=json.loads(Path('data',name+'.json').read_text())
    assert x['network']=='regtest' and not x.get('productionEnabled',x.get('production'))
    return x
r=load('btc-regtest')
assert r['peers']==0 and r['confirmed'] and r['wrongAmountRejected'] and not r['pqSecurityProven']
c=load('btc-change')
assert c['changeRestoredFromBackup'] and c['swappedCredentialsRejected']
assert c['independentEncryptedLocks']==c['useReservations']==2
assert all(t['confirmed'] and t['modifiedDestinationRejected'] for t in c['receipts'])
assert sum(t['feeSats'] for t in c['receipts'])==c['totalSyntheticFeeSats']
p=load('btc-cpfp')
assert p['parentProofCount']==p['parentSubmitCalls']==1
assert p['parentWitnessUnchanged'] and p['childReplaced'] and p['confirmedTogether']
for step in p['stages']:
    assert p['parentVbytes']+step['childVbytes']==step['totalVbytes']
    assert p['parentFeeSats']+step['childFeeSats']==step['totalSats']
    print('Package sat/vB',round(step['totalSats']/step['totalVbytes'],2))
s=load('retained')
assert s['sharedWitness'] and not s['fullRollbackProtected']
remaining=s['deposit']
for x in s['steps']:
    assert x['status']=='CONFIRMED' and x['changeIndex']==0
    remaining-=int(x['conventionalRecipientSat'])+x['fee']
    assert remaining==int(x['experimentalChangeSat'])
assert remaining==396000
# Two possible histories with the same observations available to a restored device.
def visible(history):
    return tuple(history[k] for k in ('backup','utxo','tip','mempool'))
unused=dict(backup='snapshot',utxo='unspent',tip=101,mempool=(),privateUse=False)
disclosed=dict(unused,privateUse=True)
assert visible(unused)==visible(disclosed) and unused['privateUse']!=disclosed['privateUse']
print('PASS accounting and observation collision. Freshness unresolved. Do not sign.')
