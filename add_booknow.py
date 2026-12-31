import glob,re
GOLD="background: linear-gradient(120deg, #8E6A2C, #D6B06A 38%, #F6E3B4 52%, #D6B06A 66%, #8E6A2C); color: #140F04; border-radius: 999px; text-transform: uppercase; letter-spacing: 0.12em; font-size: 13px; text-decoration: none; font-weight: 600; padding: 14px 30px; display: inline-block; margin-top: 22px"
MARK='data-booknow'
n=0;skip=[]
for f in sorted(glob.glob('locations/*/index.html')):
    s=open(f,encoding='utf-8').read()
    if MARK in s: continue
    m=re.search(r'</h1>',s)
    if not m: skip.append(f);continue
    btn='<div><a %s href="../../booking.html" style="%s">Book now</a></div>'%(MARK,GOLD)
    s=s[:m.end()]+btn+s[m.end():]
    open(f,'w',encoding='utf-8').write(s);n+=1
print(n,skip)
