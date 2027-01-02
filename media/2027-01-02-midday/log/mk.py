import math,json,sys
C={"A":(4,37,True),"B":(8,52,True),"C":(2,48,False),"D":(7,22,False)}
def svg(h,m,nums):
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600"><rect width="600" height="600" fill="#f4f1ea"/><circle cx="300" cy="300" r="260" fill="#fff" stroke="#222" stroke-width="12"/>']
    for i in range(60):
        a=math.radians(i*6);L=30 if i%5==0 else 12;w=6 if i%5==0 else 2
        s.append(f'<line x1="{300+240*math.sin(a):.1f}" y1="{300-240*math.cos(a):.1f}" x2="{300+(240-L)*math.sin(a):.1f}" y2="{300-(240-L)*math.cos(a):.1f}" stroke="#222" stroke-width="{w}"/>')
    if nums:
        for n in range(1,13):
            a=math.radians(n*30);s.append(f'<text x="{300+180*math.sin(a):.1f}" y="{300-180*math.cos(a)+16:.1f}" font-family="Arial" font-size="46" text-anchor="middle" fill="#222">{n}</text>')
    ha=math.radians((h%12+m/60)*30);ma=math.radians(m*6)
    s.append(f'<line x1="300" y1="300" x2="{300+130*math.sin(ha):.1f}" y2="{300-130*math.cos(ha):.1f}" stroke="#111" stroke-width="16" stroke-linecap="round"/>')
    s.append(f'<line x1="300" y1="300" x2="{300+210*math.sin(ma):.1f}" y2="{300-210*math.cos(ma):.1f}" stroke="#111" stroke-width="9" stroke-linecap="round"/>')
    s.append('<circle cx="300" cy="300" r="14" fill="#111"/></svg>');return ''.join(s)
for k,(h,m,n) in C.items(): open(f'{k}.svg','w').write(svg(h,m,n))
json.dump({k:f"{h}:{m:02d}" for k,(h,m,n) in C.items()},open('truth.json','w'))
