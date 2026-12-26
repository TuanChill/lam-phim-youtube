"""In các đoạn khớp regex trong tệp HTML đã tải: doc-trang.py <tệp> <regex> <số đoạn>"""
import re,html,sys
t=open(sys.argv[1],errors='ignore').read();t=re.sub(r'(?s)<(script|style)\b.*?</\1>',' ',t);t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
for m in list(re.finditer(sys.argv[2],t,re.I))[:int(sys.argv[3])]:print('*',t[max(0,m.start()-500):m.start()+600],'\n')
