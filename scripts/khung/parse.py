import re,json,collections
scenes=[];lines=[];cur=None
for raw in (open('script1.txt').read()+'\n'+open('script2.txt').read()).splitlines():
    s=raw.strip()
    if not s: continue
    if s.startswith('##'):
        n,t,c=s[2:].split('|');cur=dict(type='card',n=int(n),title=t,color=c,lines=[]);scenes.append(cur);continue
    if s[0]=='@':
        b,t,c,ch=(s[1:].split('|')+[''])[:4]
        cur=dict(type='scene',bg=b,title=t,color=c,chars=[x.split(':') for x in ch.split(',') if x],lines=[]);scenes.append(cur);continue
    prop=None;g=re.search(r'\s*<<([\d.]+)$',s);nghi=float(g[1]) if g else 0;s=s[:g.start()] if g else s
    m=re.match(r'\[(.+?)\]\s+(.*)$',s)
    if m:
        p,s=m.groups()
        if p[0]=='#':
            k,v=p[1:].split(':',1);v,q=v.rsplit('@',1);prop=dict(kind=k,items=v.split(';'),q=[float(x) for x in q.split(',')])
        else:
            k,_,v=p.partition(':');prop=dict(kind='icon',icon=k,label=v)
    i=f'l{len(lines)+1:03d}'
    say=re.sub(r'\{(.+?)\|(.+?)\}',r'\2',s);text=re.sub(r'\{(.+?)\|(.+?)\}',r'\1',s)
    lines.append(dict(id=i,text=text,say=say));cur['lines'].append(dict(id=i,prop=prop,**(dict(nghi=nghi) if nghi else {})))
json.dump(scenes,open('scenes.json','w'),ensure_ascii=False,indent=1)
json.dump(lines,open('lines.json','w'),ensure_ascii=False,indent=1)
print(len(scenes),'canh',len(lines),'cau',sum(len(l['text'].split()) for l in lines),'tieng; max',max(len(l['text'].split()) for l in lines))
print(collections.Counter(s.get('bg') for s in scenes))
json.dump(sorted({l['prop']['icon'] for s in scenes for l in s['lines'] if l['prop'] and l['prop']['kind']=='icon'}),open('icons.json','w'))
