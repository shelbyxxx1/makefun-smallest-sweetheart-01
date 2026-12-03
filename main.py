import json,os,re
def words(tx):return re.findall(r'[^\W_]+',tx)
def names(ws):return [wd for wd in ws if wd[0].isupper() and wd!='I']
def low(ws):return [wd.lower() for wd in ws]
fn=next(fn for fn in os.listdir('/input') if fn.endswith('.in'))
dt=json.load(open('/input/'+fn,'rb'))
msg=words(dt['message'])
keys={wd.lower() for wd in msg if len(wd)>2}
rec=[]
prev=[]
for ln in dt['history']:
 ws=words(ln.split(': ',1)[1])
 if ln[0]=='u':
  if keys&{wd.lower() for wd in ws if len(wd)>2}:
   for wd in names(ws):
    if wd not in rec:rec.append(wd)
 else:prev=low(ws)
reply=dt['name']+", let's "+{'happy':'celebrate','sad':'hug','tired':'rest','anxious':'breathe','angry':'vent','excited':'get buzzing','lonely':'stay together','bored':'explore'}[dt['mood']]+'.'
if rec:reply+=' I remember '+', '.join(rec)+'.'
if low(words(reply))==prev:reply+=' tell me more.'
json.dump({'reply':reply,'remember':sorted(set(names(msg)))},open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+fn[:-2]+'out','w'))
