"""Renders stats.svg and activity-map.svg. Pure standard library."""
import os, random
HERE=os.path.dirname(os.path.abspath(__file__))
FONTS=open(os.path.join(HERE,'fonts.css')).read()
B,SAGE,ORCH,CORAL,SLATE,GOLD,CREAM='#F7F3EC','#6FA37E','#A878C9','#E08868','#3D4759','#C9A646','#FFFDF8'
BASE_CSS=("text{font-family:'Kdm','Segoe UI',Helvetica,Arial,sans-serif;font-weight:500}.disp{font-family:'Kfr',Georgia,serif;font-weight:600}"
          ".mono{font-family:'Kjb',Consolas,monospace;font-weight:700}.b{font-weight:700}"
          "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
GRAIN=('<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>'
       '<feColorMatrix values="0 0 0 0 .24 0 0 0 0 .28 0 0 0 0 .35 0 0 0 .07 0"/></filter>')
def head(W,H,title,desc,css):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc><style>{FONTS}{BASE_CSS}{css}</style>'
            f'<defs>{GRAIN}<clipPath id="bgc"><rect width="{W}" height="{H}" rx="28"/></clipPath></defs>'
            f'<g clip-path="url(#bgc)"><rect width="{W}" height="{H}" fill="{B}"/>')
def tail(W,H): return f'<rect width="{W}" height="{H}" filter="url(#gr)"/></g></svg>'
def num(v): return '—' if v is None else f'{v:,}'
def shade(hexc,f):
    h=hexc.lstrip('#'); r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    return '#%02x%02x%02x'%tuple(max(0,min(255,int(c*f))) for c in (r,g,b))

def sample_data():
    rnd=random.Random(7); weeks=[]
    for w in range(53):
        wk=[]
        for d in range(7):
            x=rnd.random(); bump=(1+((w*7+d)%23==0)*2)
            wk.append(0 if x<.45 else int(rnd.random()*6*bump)+1)
        weeks.append(wk)
    return dict(sample=True,weeks=weeks,total=None,longest=None,current=None,commits=None,prs=None,issues=None,
                stars=None,repos=None,followers=None,langs=[('Python',40),('JavaScript',25),('Java',20),('HTML',15)])

def activity(d):
    W,H=800,500; u,v,w=13.2,5.5,15.0; ox,oy=80,238; g=.07; MAXH=96
    weeks=d['weeks']; mx=max([c for wk in weeks for c in wk]+[1])
    pal=['#E6DFCF','#A9CDB4',SAGE,ORCH,CORAL]
    css=('.bar{transform-box:fill-box;transform-origin:50% 100%;animation:rs 16s cubic-bezier(.3,.9,.3,1) infinite}'
         '@keyframes rs{0%{transform:scaleY(.04)}9%{transform:scaleY(1)}93%{transform:scaleY(1)}98%{transform:scaleY(.04)}100%{transform:scaleY(.04)}}')
    s=head(W,H,'Activity map','3D city of the last year of GitHub contributions; taller towers mean more activity.',css)
    P=lambda i,j:(ox+i*u-j*v,oy+j*w)
    pts=lambda q:' '.join(f'{x:.1f},{y:.1f}' for x,y in q)
    th=14; c0,c1,c2,c3=P(-.3,-.3),P(53.3,-.3),P(53.3,7.3),P(-.3,7.3)
    s+=f'<ellipse cx="{(c3[0]+c1[0])/2:.0f}" cy="{c2[1]+th+14:.0f}" rx="350" ry="16" fill="{SLATE}" opacity=".13"/>'
    s+=f'<polygon points="{pts([c3,c2,(c2[0],c2[1]+th),(c3[0],c3[1]+th)])}" fill="{shade(SLATE,.95)}"/>'
    s+=f'<polygon points="{pts([c2,c1,(c1[0],c1[1]+th),(c2[0],c2[1]+th)])}" fill="{shade(SLATE,.7)}"/>'
    s+=f'<polygon points="{pts([c0,c1,c2,c3])}" fill="#EFE9DB" stroke="{SLATE}" stroke-opacity=".25"/>'
    peak=None
    if not d['sample']:
        for i,wk in enumerate(weeks):
            for j,c in enumerate(wk):
                if c==mx and c>0 and peak is None: peak=(i,j,c)
    cells=[(j,-i,i,j,weeks[i][j]) for i in range(len(weeks)) for j in range(len(weeks[i]))]
    for _,_,i,j,cnt in sorted(cells):
        lv=0 if cnt==0 else min(4,1+int(3.999*cnt/mx)); h=2 if cnt==0 else 5+(MAXH-5)*cnt/mx; col=pal[lv]
        a0,a1,b0,b1=i+g,i+1-g,j+g,j+1-g
        T=lambda x,y:(P(x,y)[0],P(x,y)[1]-h)
        top=[T(a0,b0),T(a1,b0),T(a1,b1),T(a0,b1)]
        front=[T(a0,b1),T(a1,b1),P(a1,b1),P(a0,b1)]; right=[T(a1,b0),T(a1,b1),P(a1,b1),P(a1,b0)]
        pk=peak and (i,j)==peak[:2]
        s+=(f'<g class="bar" style="animation-delay:{i*.04+j*.03:.2f}s"><polygon points="{pts(front)}" fill="{shade(col,.82)}"/><polygon points="{pts(right)}" fill="{shade(col,.66)}"/>'
            f'<polygon points="{pts(top)}" fill="{col}"'+(f' stroke="{GOLD}" stroke-width="1.6"' if pk else '')+'/></g>')
    if peak:
        x,y=P(peak[0]+.5,peak[1]+.5); y-=MAXH
        if y-38<122:
            s+=f'<line x1="{x+4:.1f}" y1="{y+2:.1f}" x2="{x+26:.1f}" y2="{y+2:.1f}" stroke="{GOLD}" stroke-width="1.5"/><text x="{x+32:.1f}" y="{y+8:.1f}" font-size="20" fill="{SLATE}">Best day: {peak[2]}</text>'
        else:
            s+=f'<line x1="{x:.1f}" y1="{y-6:.1f}" x2="{x:.1f}" y2="{y-30:.1f}" stroke="{GOLD}" stroke-width="1.5"/>'
            s+=f'<text x="{min(max(x,110),690):.1f}" y="{y-38:.1f}" font-size="20" text-anchor="middle" fill="{SLATE}">Best day: {peak[2]}</text>'
    s+=f'<text class="disp" x="40" y="64" font-size="46" letter-spacing="-1" fill="{SLATE}">Activity map</text>'
    s+=f'<text x="40" y="94" font-size="20" fill="{SLATE}">{"Preview shape, real data arrives after the first update run" if d["sample"] else "The last 12 months, one tower per day"}</text>'
    for k,(vv,l) in enumerate([(d['total'],'contributions'),(d['longest'],'day longest streak'),(d['current'],'day current streak')]):
        x=40+k*255
        s+=f'<text class="disp" x="{x}" y="438" font-size="40" fill="{SLATE}">{num(vv)}</text><text x="{x}" y="466" font-size="20" fill="{SLATE}">{l}</text>'
    for k,col in enumerate(pal): s+=f'<rect x="{560+k*24}" y="46" width="18" height="18" rx="4" fill="{col}"/>'
    s+=f'<text x="552" y="61" font-size="18" text-anchor="end" fill="{SLATE}">less</text><text x="690" y="61" font-size="18" fill="{SLATE}">more</text>'
    return s+tail(W,H)

def stats(d):
    W,H=800,540
    css=('.t{animation:tl 12s ease-in-out infinite backwards}@keyframes tl{0%{opacity:0;transform:translateY(24px)}5%{opacity:1;transform:translateY(0)}92%{opacity:1;transform:translateY(0)}97%{opacity:0;transform:translateY(-12px)}100%{opacity:0}}'
         '.seg{animation:dr 2s cubic-bezier(.3,.9,.3,1) backwards}@keyframes dr{from{stroke-dasharray:0 600}}')
    s=head(W,H,'GitHub stats','GitHub totals for the last year and most used languages.',css)
    s+=f'<text class="disp" x="40" y="68" font-size="46" letter-spacing="-1" fill="{SLATE}">GitHub stats</text>'
    s+=f'<text x="40" y="98" font-size="20" fill="{SLATE}">{"Preview, real numbers arrive after the first update run" if d["sample"] else "Totals from the last 12 months"}</text>'
    tiles=[('Commits',d['commits'],SAGE),('Pull requests',d['prs'],ORCH),('Issues',d['issues'],CORAL),('Stars earned',d['stars'],SLATE)]
    for k,(l,v,c) in enumerate(tiles):
        x=30+(k%2)*205; y=122+(k//2)*136
        s+=(f'<g class="t" style="animation-delay:{.3+k*.25}s"><g transform="translate({x},{y})"><rect x="7" y="9" width="190" height="120" rx="20" fill="{c}" opacity=".8"/>'
            f'<rect width="190" height="120" rx="20" fill="{CREAM}" stroke="{SLATE}" stroke-opacity=".22" stroke-width="1.5"/>'
            f'<text class="disp" x="20" y="62" font-size="44" fill="{SLATE}">{num(v)}</text><text x="20" y="96" font-size="21" fill="{SLATE}">{l}</text>'
            +(f'<line x1="22" y1=".8" x2="168" y2=".8" stroke="{GOLD}" stroke-width="1.5"/>' if k==0 else '')+'</g></g>')
    for k,(l,v) in enumerate([('Public repos',d['repos']),('Followers',d['followers'])]):
        x=30+k*205
        s+=(f'<g class="t" style="animation-delay:{1.3+k*.25}s"><g transform="translate({x},394)"><rect width="190" height="96" rx="20" fill="{SLATE}"/>'
            f'<text class="disp" x="20" y="52" font-size="38" fill="#fff">{num(v)}</text><text x="20" y="80" font-size="21" fill="#fff">{l}</text></g></g>')
    cols=[SAGE,ORCH,CORAL,SLATE,'#A9CDB4']; langs=d['langs'][:5]; tot=sum(p for _,p in langs) or 1
    R=88; C=2*3.14159265*R; off=0; cx,cy=610,215
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#E6DFCF" stroke-width="28"/>'
    for k,(n,p) in enumerate(langs):
        ln=C*p/tot
        s+=f'<circle class="seg" style="animation-delay:{.4+k*.2}s" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{cols[k]}" stroke-width="28" stroke-dasharray="{max(ln-3,1):.1f} {C:.1f}" stroke-dashoffset="{-off:.1f}" transform="rotate(-90 {cx} {cy})"/>'
        off+=ln
    s+=f'<text class="disp" x="{cx}" y="{cy+7}" font-size="22" text-anchor="middle" fill="{SLATE}">Languages</text>'
    for k,(n,p) in enumerate(langs):
        y=345+k*32
        s+=f'<rect x="478" y="{y-16}" width="20" height="20" rx="5" fill="{cols[k]}"/><text x="510" y="{y}" font-size="22" fill="{SLATE}">{n}</text><text x="770" y="{y}" font-size="22" text-anchor="end" fill="{SLATE}">{round(100*p/tot)}%</text>'
    return s+tail(W,H)

def write_all(d,outdir):
    os.makedirs(outdir,exist_ok=True)
    open(os.path.join(outdir,'activity-map.svg'),'w').write(activity(d))
    open(os.path.join(outdir,'stats.svg'),'w').write(stats(d))
if __name__=='__main__': write_all(sample_data(),os.path.join(HERE,'..','assets'))
