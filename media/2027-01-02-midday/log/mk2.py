import math,json
ROM=["XII","I","II","III","IV","V","VI","VII","VIII","IX","X","XI"]
def svg(h,m,marks="ticks",nums=None,rot=0,sec=None):
    s=['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600"><rect width="600" height="600" fill="#f4f1ea"/><circle cx="300" cy="300" r="260" fill="#fff" stroke="#222" stroke-width="12"/>',f'<g transform="rotate({rot} 300 300)">']
    if marks=="ticks":
        for i in range(60):
            a=math.radians(i*6);L=30 if i%5==0 else 12;w=6 if i%5==0 else 2
            s.append(f'<line x1="{300+240*math.sin(a):.1f}" y1="{300-240*math.cos(a):.1f}" x2="{300+(240-L)*math.sin(a):.1f}" y2="{300-(240-L)*math.cos(a):.1f}" stroke="#222" stroke-width="{w}"/>')
    if nums:
        for n in range(1,13):
            a=math.radians(n*30);t=str(n) if nums=="arabic" else ROM[n%12]
            s.append(f'<text x="{300+180*math.sin(a):.1f}" y="{300-180*math.cos(a)+16:.1f}" font-family="Georgia" font-size="42" text-anchor="middle" fill="#222">{t}</text>')
    ha=math.radians((h%12+m/60)*30);ma=math.radians(m*6)
    s.append(f'<line x1="300" y1="300" x2="{300+130*math.sin(ha):.1f}" y2="{300-130*math.cos(ha):.1f}" stroke="#111" stroke-width="16" stroke-linecap="round"/>')
    s.append(f'<line x1="300" y1="300" x2="{300+210*math.sin(ma):.1f}" y2="{300-210*math.cos(ma):.1f}" stroke="#111" stroke-width="9" stroke-linecap="round"/>')
    if sec is not None:
        sa=math.radians(sec*6);s.append(f'<line x1="300" y1="300" x2="{300+225*math.sin(sa):.1f}" y2="{300-225*math.cos(sa):.1f}" stroke="#c0392b" stroke-width="3"/>')
    s.append('<circle cx="300" cy="300" r="14" fill="#111"/></g></svg>');return ''.join(s)
C={"E":dict(h=3,m=41,marks="none"),"F":dict(h=5,m=27,nums="arabic"),"G":dict(h=9,m=27,nums="roman",marks="none"),"H":dict(h=1,m=15,nums="arabic",rot=90),"I":dict(h=6,m=3,nums="arabic",sec=40),"J":dict(h=10,m=54,marks="none")}
T={}
for k,a in C.items(): open(k+'.svg','w').write(svg(**a)); T[k]=f"{a['h']}:{a['m']:02d}"
json.dump(T,open('truth2.json','w'));print(T)
