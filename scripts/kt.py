"""Xem một video đã công khai thật chưa, nhìn từ ngoài: kt.py <mã video> …"""
import re,sys,urllib.request
for i in sys.argv[1:]:
    s=urllib.request.urlopen(urllib.request.Request('https://www.youtube.com/watch?v='+i,headers={'User-Agent':'Mozilla/5.0','Accept-Language':'vi'}),timeout=40).read().decode()
    g=lambda k:(re.search(k,s) or [None,'?'])[1]
    print(i,g(r'"title":"([^"]{5,120})"'),'| private',g(r'"isPrivate":(\w+)'),'unlisted',g(r'"isUnlisted":(\w+)'),g(r'"playabilityStatus":\{"status":"(\w+)"'),g(r'"lengthSeconds":"(\d+)"'),g(r'"author":"([^"]+)"'),'phu de vi','"languageCode":"vi"' in s,'ghi cong',any(w in s for w in('VieNeu','Fluent Emoji','Be Vietnam Pro')))
