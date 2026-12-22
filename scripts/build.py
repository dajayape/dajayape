"""Build every SVG, README.md and preview.html. Usage: build.py [outdir] [seek-seconds]
With seek-seconds the animations are frozen at that moment (for screenshots)."""
import json,os,re,sys,random,textwrap,math
from html import escape as X
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=sys.argv[1] if len(sys.argv)>1 else ROOT
SEEK=float(sys.argv[2]) if len(sys.argv)>2 else None
D=json.load(open(ROOT+'/scripts/data.json'))
W=846; M=False # 846 is GitHub's README column: drawn 1:1, so pixels stay sharp
# # M: narrow layout, 380 wide, drawn for phones and GitHub's tablet column
PAD=lambda: 16 if M else 24
w=lambda a:f'rgba(255,255,255,{a})'
k=lambda a:f'rgba(0,0,0,{a})'
TH={'dark':dict(bg='#000',fg='#fff',mid=w(.62),line=w(.2),none=w(.07),g=['#fff',w(.74),w(.5),w(.27),w(.14)]),
    'light':dict(bg='#fff',fg='#000',mid=k(.64),line=k(.22),none=k(.07),g=['#000',k(.76),k(.58),k(.28),k(.14)])}
FONT="ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
def dl(s): return f'animation-delay:{s-(SEEK or 0):.2f}s'
def svg(name,h,body,t,label,w=None):
    w=w or W; h=round(h)
    pause='*{animation-play-state:paused!important}' if SEEK is not None else ''
    css=f'''text{{font-family:{FONT};fill:{t['fg']};font-size:16px}}.m{{fill:{t['mid']}}}.b{{font-weight:700}}
@keyframes on{{from{{opacity:0}}to{{opacity:1}}}}@keyframes bl{{50%{{opacity:0}}}}@keyframes up{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
@keyframes gl{{0%,94%,100%{{transform:none}}95%{{transform:translateX(9px)}}97%{{transform:translateX(-6px)}}98%{{transform:translateX(3px)}}}}
@keyframes tw{{50%{{opacity:.35}}}}
.o{{animation:on .45s ease-out both}}.c{{animation:bl 1.1s steps(1) infinite}}.u{{animation:up .7s steps(9) both;transform-box:fill-box;transform-origin:bottom}}.g{{animation:gl 7s steps(1) infinite}}.t{{animation:tw 4s steps(4) infinite}}
@keyframes px{{0%,56%,81%,100%{{opacity:1}}60%,76%{{opacity:0}}}}@keyframes ga{{0%,56%,69%,100%{{opacity:0}}60%,66%{{opacity:1}}}}@keyframes gb{{0%,66%,81%,100%{{opacity:0}}69%,76%{{opacity:1}}}}
@keyframes qb{{0%,56%{{opacity:1;transform:none}}60%{{opacity:0;transform:none}}61%,75%{{opacity:0;transform:scaleY(0)}}77%{{opacity:1;transform:scaleY(0);animation-timing-function:cubic-bezier(.2,.8,.2,1)}}91%,100%{{opacity:1;transform:none}}}}
.x{{animation:px 8s linear infinite}}.y,.z{{opacity:0}}.y{{animation:ga 8s linear infinite}}.z{{animation:gb 8s linear infinite}}.q{{animation:qb 8s linear infinite;transform-box:fill-box;transform-origin:bottom}}
{pause}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'''
    os.makedirs(OUT+'/assets',exist_ok=True)
    mode='dark' if t is TH['dark'] else 'light'
    open(f'{OUT}/assets/{name}{"-m" if M else ""}-{mode}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{X(label)}"><title>{X(label)}</title><style>{css}</style>{body}</svg>')
def T(x,y,s,c='',size=None,anchor='',extra=''):
    st=(f'font-size:{size}px;' if size else '')+extra
    return f'<text x="{x}" y="{y}" class="{c}"'+(f' style="{st}"' if st else '')+(f' text-anchor="{anchor}"' if anchor else '')+f' xml:space="preserve">{X(s)}</text>'
GLYPH='#%@&$*+=/<>01X'
RND=random.Random(5)
def junk(n,cs=GLYPH): return ''.join(RND.choice(cs) for _ in range(n))
def morph(d,solid,a,b,cls='x'):
    """solid art that breaks into ASCII frames a, b and re-forms, every 8s; d shifts its place in the loop"""
    st=dl(-5.7+d); return f'<g class="{cls}" style="{st}">{solid}</g><g class="y" style="{st}">{a}</g><g class="z" style="{st}">{b}</g>'
def box(x,y,w,h,title,t):
    x+=.5 if x%1==0 else 0; y+=.5; w-=1; h-=1; tw=len(title)*9.7+16
    return f'<path d="M{x+16} {y}H{x}V{y+h}H{x+w}V{y}H{x+16+tw:.0f}" fill="none" stroke="{t["line"]}"/>'+T(x+24,y+5,title,'b')
def icon(n,x,y,s,fill):
    p=re.search(r' d="([^"]+)"',open(f'{ROOT}/assets/icons/{n}.svg').read()).group(1)
    return f'<path transform="translate({x} {y}) scale({s/24})" fill="{fill}" d="{p}"/>'
def sq(x,y,s): return f'M{x} {y}h{s}v{s}h-{s}z'
BITS='01000100' # "D" in binary
GL={'0':['.###.']*2+['##.##']*8+['.###.']*2,'1':['.##..']*2+['###..']*2+['.##..']*6+['#####']*2}

ROLE={ # 11x11 pixel icons
'code':['...........','...........','..#...#.#..','.#....#..#.','#....#....#','#....#....#','#....#....#','.#..#....#.','..#.#...#..','...........','...........'],
'phone':['..#######..','..#.....#..','..#.....#..','..#.....#..','..#.....#..','..#.....#..','..#.....#..','..#.....#..','..#######..','..###.###..','..#######..'],
'server':['###########','#.........#','#.#.#.###.#','#.........#','###########','...........','###########','#.........#','#.#.#.###.#','#.........#','###########'],
'chip':['..#..#..#..','..#..#..#..','###########','..#.....#..','..#.###.#..','###.###.###','..#.###.#..','..#.....#..','###########','..#..#..#..','..#..#..#..']}
CSS_NAME='''<style>@keyframes wv{0%,16%,100%{transform:none}5%{transform:translateY(-6px) scale(.5)}10%{transform:translateY(2px) scale(1.04)}}
@keyframes nz{0%,100%{opacity:0}35%{opacity:.9}70%{opacity:.25}}
.w{animation:wv 4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}.y text,.z text{font-size:12px;font-weight:700}.n{opacity:.4;font-size:11px;animation:nz 5s ease-in-out infinite}</style>'''
def name(t,ox,oy,P):
    """01000100: a wave runs through it every 4s; every 8s the pixels break into ASCII and re-form.
    The loop starts inside the ASCII phase, so that is also the intro."""
    r=random.Random(11); K=12; cols=len(BITS)*6-1
    o=CSS_NAME.replace('12px',f'{P*1.2:.1f}px')+'<style>'+''.join(f'.c{c}{{{dl(1.2+c*.034)}}}' for c in range(cols))+'</style>'
    lit={(i*6+c,y) for i,ch in enumerate(BITS) for y,row in enumerate(GL[ch]) for c,v in enumerate(row) if v=='#'}
    B=[['','',''] for _ in range(K)] # pixels are dealt into K groups that morph at slightly different times
    for y in range(12):
        for c in range(cols):
            x,Y=round(ox+c*P,1),round(oy+y*P,1)
            if (c,y) in lit:
                b=B[r.randrange(K)]
                b[0]+=f'<rect class="w c{c}" x="{x}" y="{Y}" width="{P-1}" height="{P-1}"/>'
                for k in (1,2): b[k]+=f'<text x="{x+P*.45:.1f}" y="{Y+P*.9:.1f}" text-anchor="middle">{X(r.choice("#%@&$*+=/<>01X"))}</text>'
    for i,(a,b,c) in enumerate(B): o+=morph(i*.9/K,f'<g fill="{t["fg"]}">{a}</g>',b,c)
    return o
def rain():
    """ASCII rain behind the hood; every column falls at its own speed."""
    r=random.Random(23); o='<style>@keyframes rn{from{transform:translateY(-190px)}to{transform:translateY(290px)}}.r{animation:rn linear infinite}.r text{font-size:12px}</style>'
    for c in range(20):
        n=r.randrange(6,14); d=r.uniform(4.5,10)
        o+=f'<g class="r" style="animation-duration:{d:.1f}s;{dl(-r.random()*d)}">'+''.join(f'<text x="{4+c*14}" y="{12+k*13}" opacity="{.06+.5*((k+1)/n)**2:.2f}">{X(r.choice("01<>/#$%+=*:"))}</text>' for k in range(n))+'</g>'
    return o
def portrait(t,ox,oy):
    """Pixel portrait on a transparent page: rain only outside the figure, everything fades out at the bottom."""
    C=4; n=len(D['portrait']); S=n*C; sil=''
    span=[[x for x,ch in enumerate(row) if ch!='0'] for row in D['portrait']]
    med=lambda v: sorted(v)[len(v)//2]
    for y in range(n): # smoothed outline of the figure
        near=[o for o in span[max(0,y-3):y+4] if o]
        if span[y]: a,e=med([o[0] for o in near]),med([o[-1] for o in near])+1; sil+=f'M{a*C} {y*C}h{(e-a)*C}v{C}H{a*C}z'
    b=f'<g transform="translate({ox} {oy})"><defs><linearGradient id="fd" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="{S}" height="{S}"><rect width="{S}" height="{S}" fill="url(#fd)"/></mask><clipPath id="out"><path clip-rule="evenodd" d="M0 0H{S}V{S}H0z{sil}"/></clipPath></defs><g mask="url(#mk)"><g clip-path="url(#out)">{rain()}</g>'
    dark=t is TH['dark']
    if not dark: b+=f'<path d="{sil}" fill="#000" shape-rendering="crispEdges"/>'
    sh=['']+[f'rgba(255,255,255,{a})' for a in (.2,.42,.7,1)]
    for band in range(14):
        paths={}
        for y in range(band*5,band*5+5):
            row=D['portrait'][y]; x=0
            if not dark: # rim light would eat into the hood on a white page: keep the mask, drop the edges, dim the folds
                o=span[y] or [0]; row=''.join(ch if 15<=y<=49 and 17<=i<=40 else '0' if i<o[0]+5 or i>o[-1]-5 else min(ch,'1') for i,ch in enumerate(row))
            while x<n:
                e=x
                while e<n and row[e]==row[x]: e+=1
                if row[x]!='0': paths[int(row[x])]=paths.get(int(row[x]),'')+f'M{x*C} {y*C}h{(e-x)*C}v{C}h-{(e-x)*C}z'
                x=e
        g=''.join(f'<path shape-rendering="crispEdges" fill="{sh[k]}" d="{v}"/>' for k,v in sorted(paths.items()))
        if band in(4,5,7,9): g=f'<g class="g" style="{dl(3+band*.03)}">{g}</g>'
        b+=f'<g class="o" style="{dl(.1+band*.07)}">{g}</g>'
    return b+'</g></g>'
def banner(t):
    if M: b=portrait(t,50,16); x0,y0,P=16,322,7
    else: b=portrait(t,24,24); x0,y0,P=336,42,10
    b+=T(x0,y0,'$ whoami','m')+name(t,x0,y0+16,P)
    y=y0+(140 if M else 174)
    for i,(ic,s) in enumerate([('code','Fullstack Developer'),('phone','Mobile Developer'),('server','DevOps Engineer'),('chip','Machine Learning Engineer')]):
        x,yy=(x0,y+i*32) if M else (x0+i%2*226,y+i//2*32)
        d=''.join(sq(x+c*2,yy-16+r*2,2) for r,row in enumerate(ROLE[ic]) for c,v in enumerate(row) if v=='#')
        b+=f'<g class="o" style="{dl(.6+i*.2)}"><path shape-rendering="crispEdges" fill="{t["fg"]}" d="{d}"/>'+T(x+30,yy,s,'b',15)+'</g>'
    y+=138 if M else 79
    b+=f'<g class="o" style="{dl(1.5)}"><path transform="translate({x0} {y-17})" fill="{t["mid"]}" fill-rule="evenodd" d="M8 0a8 8 0 0 1 8 8c0 6-8 14-8 14s-8-8-8-14a8 8 0 0 1 8-8zm0 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6z"/>'+T(x0+(30 if M else 26),y,'Bandung, Indonesia','m')+f'</g><rect class="c" x="{x0+(214 if M else 210)}" y="{y-14}" width="10" height="18" fill="{t["fg"]}"/>'
    svg('banner',y+(24 if M else 33),b,t,'Daffa. Fullstack Developer, Mobile Developer, DevOps Engineer, Machine Learning Engineer. Bandung, Indonesia')
ABOUT=[["Yo, I'm Daffa Jaya Perkasa. I build the whole thing: web, mobile, ML,","and the servers that keep it all alive."],
["No cap, no shortcuts. I only ship what I'd trust with my own data.","I test before I flex, and if it breaks, I own it and fix it."],
["Don't know something? I'll say so straight up, then go figure it out."]]
ABOUT_TEXT=' '.join(' '.join(q) for q in ABOUT)
def about(t):
    p=PAD(); fs=15 if M else 17; lh=24 if M else 28
    b=T(p,54,'$ cat about.md','m'); y=90
    for q in ABOUT:
        ls=textwrap.wrap(' '.join(q),38) if M else q
        for l in ls: b+=T(p,y,l,size=fs); y+=lh
        y+=14
    end=y-lh-14; x=p+len(ls[-1])*fs*.6+8
    b+=f'<rect class="c" x="{x:.0f}" y="{end-15}" width="10" height="18" fill="{t["fg"]}"/>'
    svg('about',end+36,box(1,16,W-2,end+12,'~/about',t)+b,t,'About: '+ABOUT_TEXT)
STACK=[('typescript','TypeScript'),('javascript','JavaScript'),('python','Python'),('go','Go'),('dart','Dart'),('php','PHP'),('cplusplus','C++'),('nextdotjs','Next.js'),('react','React'),('tailwindcss','Tailwind'),('laravel','Laravel'),('fastapi','FastAPI'),('flutter','Flutter'),('pytorch','PyTorch'),('huggingface','HuggingFace'),('postgresql','PostgreSQL'),('redis','Redis'),('docker','Docker'),('githubactions','Actions'),('linux','Linux'),('gnubash','Bash')]
def stack(t):
    nc=3 if M else 7; rows=-(-len(STACK)//nc); rh=94 if M else 102; h=66+rows*rh
    b=box(1,16,W-2,h,'~/stack',t)+T(PAD(),54,'$ ls ~/stack','m')
    for i,(n,l) in enumerate(STACK):
        c,q=i%nc,i//nc; cx=round(72+c*118 if M else 76+c*114.6,1); y=84+q*rh
        art=lambda: ''.join(T(cx,y+11+k*12,junk(5),'b',13,'middle') for k in range(3))+T(cx,y+64,junk(len(l)),'m',14,'middle')
        b+=morph(c*.22+q*(.3 if M else .35),icon(n,round(cx-19,1),y,38,t['fg'])+T(cx,y+64,l,'m',14,'middle'),art(),art())
    svg('stack',h+24,b,t,'Stack: '+', '.join(l for _,l in STACK))
def heatmap(t):
    per=27 if M else 99; h=328 if M else 200
    b=box(1,16,W-2,h,'~/contributions',t)+T(PAD(),54,'$ ./contributions --by day','m')
    if not M: b+=T(W-24,54,'synced '+D['as_of'],'m',14,'end')
    act=sorted(n for w in D['weeks'] for _,n in w if n); q=[act[len(act)*k//4] for k in (1,2,3)] if act else [1,2,3]
    empty=t['none']; fill=[empty]+[t['g'][k] for k in (3,2,1,0)]
    pit=13 if M else 15; cs=11 if M else 12; last=None; lx=-99
    for c,w in enumerate(D['weeks']):
        k,cc=divmod(c,per); oy=k*128; x=round((16 if M else 26)+cc*pit,1); m=w[0][0][5:7]
        if cc==0: last=None; lx=-99
        if m!=last and cc-lx>2 and cc<per-2 and c<len(D['weeks'])-1:
            b+=T(x,82+oy,'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m)-1],'m',13); lx=cc
        last=m
        for half in (0,1): # two offset halves per column make the scan edge ragged
            so={}; a=z=''
            for r,(day,n) in enumerate(w):
                if (r*3+c)%2!=half: continue
                lv=(1+sum(n>=k for k in q)) if n else 0; y=92+oy+r*pit
                so[lv]=so.get(lv,'')+sq(x,round(y,1),cs)
                ch=lambda: T(round(x+cs/2,1),round(y+cs*.9,1),RND.choice(['.','+=:','*x+','%&$','#@X'][lv]),'b' if lv else 'm',cs+2,'middle')
                a+=ch(); z+=ch()
            if so: b+=morph(c*.085+half*.25,''.join(f'<path shape-rendering="crispEdges" fill="{fill[k]}" d="{v}"/>' for k,v in sorted(so.items())),a,z)
    svg('heatmap',h+24,b,t,f"{D['total']} contributions in the last year, shown by day")
def stats(t):
    b=box(1,16,W-2,308,'~/contributions',t)+T(PAD(),54,'$ ./contributions --by month','m')+'<g transform="translate(0 36)">'
    b+=f'<path d="M{PAD()} 250H{W-PAD()}" stroke="{t["line"]}" shape-rendering="crispEdges"/>'
    unit=max(1,-(-max(v for _,v in D['months'])//18)) # tallest bar is 18 blocks
    for i,(m,v) in enumerate(D['months']):
        bw,gx,fs=(21,29.2,11) if M else (48,65,13); x=round((17 if M else 42)+i*gx,1); n=-(-v//unit); top=246-n*10
        p=''.join(f'M{x} {246-(k+1)*10}h{bw}v8h-{bw}z' for k in range(n))
        art=lambda: ''.join(T(x+bw/2,246-k*10,junk(3 if M else 6),'b',fs,'middle') for k in range(n))
        if n: b+=morph(i*.16,f'<path fill="{t["fg"]}" d="{p}"/>',art(),art(),'q')
        b+=T(x+bw/2,top-6,str(v),'m',fs,'middle')+T(x+bw/2,272,m,'',12 if M else 14,'middle')
    y0=348; b+='</g>'+box(1,y0,W-2 if M else 540,288,'~/languages',t)+T(PAD(),y0+38,'$ ./languages --top','m')
    G=t['g']; ink=lambda k: t['bg'] if k<3 else t['fg']; y1=y0+34
    for i,(x,y,w,h,k,l,p,cs) in enumerate([(20,24,290,120,0,'Python','33%','#@%&'),(20,148,290,88,1,'TypeScript','26%','<>/='),(314,24,207,108,2,'PHP','21%','$?>'),(314,136,116,100,3,'Dart','11%','*+x'),(434,136,87,32,4,'JS 3%','',''),(434,172,87,30,4,'C++ 3%','',''),(434,206,87,30,4,'etc 3%','','')]):
        if M: x,w=round(16+(x-20)*.695),round(w*.695)
        Y=y1+y; ps=26 if k<3 else 20
        def lab(col):
            f=f'fill:{col}'
            return T(x+12,Y+26,l,'b',16,extra=f)+T(x+12,Y+h-14,p,'b',ps,extra=f) if p else T(x+10,Y+20,l,'b',13,extra=f)
        def art():
            if not p: return T(x+10,Y+20,junk(len(l)),'b',13)
            o=''; nc=int((w-8)//8.4)
            for q in range(int((h-6)//14)):
                yy=Y+15+q*14; skip=0
                if yy-14<Y+30 and yy>Y+10: skip=int((len(l)*9.6+22)//8.4)
                if yy>Y+h-16-ps and yy-12<Y+h-8: skip=max(skip,int((len(p)*ps*.6+22)//8.4))
                o+=T(round(x+4+skip*8.4,1),yy,junk(nc-skip,cs),'m',14)
            return o+lab(t['fg'])
        b+=morph(i*.45,f'<rect x="{x}" y="{Y}" width="{w}" height="{h}" fill="{G[k]}"/>'+lab(ink(k)),art(),art())
    sx,sy=(16,y0+312) if M else (580,y0)
    b+=box(sx-23 if not M else 1,sy,W-558 if not M else W-2,288,'~/streak',t)+T(sx,sy+38,'$ ./streak','m')
    for i,(v,l) in enumerate([(f"{D['total']:,}",'contributions'),(str(D['current']),'current streak, days'),(str(D['longest']),'longest streak, days')]):
        y=sy+88+i*76; bar=lambda: T(sx,y,junk(11),'b',34)
        b+=morph(.6+i*.5,T(sx,y,v,'b',34),bar(),bar())+T(sx,y+22,l,'m',14)
        if i: b+=f'<path d="M{sx} {y-40}H{W-PAD()}" stroke="{t["line"]}" shape-rendering="crispEdges"/>'
    svg('stats',sy+296,b,t,f"{D['total']} contributions in the last year, current streak {D['current']} days, longest streak {D['longest']} days. Top languages: Python, TypeScript, PHP, Dart")
# projects.json: [{"name": "...", "desc": "...", "stack": ["Go", "Next.js"], "url": "https://..."}]
PROJ=json.load(open(ROOT+'/projects.json'))
def slug(p): return 'project-'+re.sub(r'[^a-z0-9]+','-',p['name'].lower()).strip('-')
def projects(t):
    n=len(PROJ)
    if not n:
        ls=['Picking the ones to open source.','Coming soon.'] if M else ['Picking the ones to open source. Coming soon.']; fs=15 if M else 17; e=92+24*(len(ls)-1)
        b=box(1,16,W-2,e+20,'~/projects',t)+T(PAD(),56,'$ ls ~/projects','m')+''.join(T(PAD(),92+i*24,l,size=fs) for i,l in enumerate(ls))
        svg('projects',e+44,b+f'<rect class="c" x="{PAD()+len(ls[-1])*fs*.6+8:.0f}" y="{e-15}" width="10" height="18" fill="{t["fg"]}"/>',t,'Projects: coming soon'); return
    c=f'{n} project'+'s'*(n>1); w=len(c)*8.5+16
    b=f'<path d="M0 24.5H16M129 24.5H{W-16-w:.0f}M{W-16} 24.5H{W}" stroke="{t["line"]}"/>'+T(24,29,'~/projects','b')+T(W-24,29,c,'m',14,'end')
    svg('projects',44,b,t,'Projects')
    for k,p in enumerate(PROJ):
        x=1 if M else 1+k%2*7  # outer edges line up with the full-width panels
        d=textwrap.wrap(p['desc'],36 if M else 40,max_lines=2,placeholder='...')
        cw=378 if M else 411
        b=box(x,14,cw,136,p['name'],t)+''.join(T(x+20,56+i*25,l,size=15) for i,l in enumerate(d))+T(x+20,126,' / '.join(p.get('stack',[])),'m',14)
        if p.get('url'): b+=T(x+cw-20,126,'->','b',16,'end')
        svg(slug(p),158,b,t,p['name']+': '+p['desc'],380 if M else 420)
EMAIL='dajayape@gmail.com'
def social(t):
    svg('email',52,f'<rect x="1" y="1" width="278" height="50" fill="none" stroke="{t["mid"]}" shape-rendering="crispEdges"/>'+icon('gmail',24,14,24,t['fg'])+T(64,32,EMAIL,'b'),t,'Email '+EMAIL,280)
def footer(t):
    """A sea of ASCII: 24 frames of overlapping waves, denser toward the solid band."""
    N,R,C=48,10,(45 if M else 100); fps=15; ramp=' .:-=+*#%@'; tau=2*math.pi
    b=f'<style>@keyframes fr{{0%{{opacity:1}}{100/N:.3f}%,100%{{opacity:0}}}}.f{{opacity:0;animation:fr {N/fps}s steps(1) infinite}}.f text{{font-size:14px;font-weight:700;white-space:pre}}@media(prefers-reduced-motion:reduce){{.f0{{opacity:1}}}}</style>'
    b+=T(PAD(),30,'$ logout','m')+f'<rect class="c" x="{PAD()+88}" y="16" width="10" height="18" fill="{t["fg"]}"/>'
    for f in range(N):
        p=tau*f/N; b+=f'<g class="f f{f}" style="{dl(f/fps-N/fps)}">'
        for y in range(R):
            row=''
            for x in range(C):
                u=x/100*tau if M else x/C*tau
                surf=2.9+1.5*math.sin(2*u-p)+.9*math.sin(5*u+p)+.6*math.sin(9*u-2*p)
                depth=(y-surf)/(R-surf)
                v=0 if depth<0 else .12+depth*.8+.13*math.sin(7*u+y*1.3-2*p)
                row+=ramp[max(0,min(9,int(v*10)))]
            b+=f'<text x="0" y="{58+y*12}" textLength="{W}" xml:space="preserve">{X(row)}</text>'
        b+='</g>'
    b+=T(PAD(),200,'Connection closed.','b',18)
    svg('footer',214,b,t,'Connection closed.')
for W,M in ((846,False),(380,True)):
    for t in TH.values():
        for f in (banner,about,stack,heatmap,stats,projects,footer)+(() if M else (social,)):
            RND.seed(5); f(t) # same noise every build, so daily commits stay small
W,M=846,False
# Phones, and 768-1011px where GitHub puts the sidebar beside a narrow README, get the narrow drawing.
NARROW=['(max-width: 600px)','(min-width: 768px) and (max-width: 1011px)']
def pic(n,alt,w='100%'):
    src=''
    if n!='email':
        for q in NARROW: src+=f'<source media="{q} and (prefers-color-scheme: dark)" srcset="assets/{n}-m-dark.svg"><source media="{q}" srcset="assets/{n}-m-light.svg">'
    src+=f'<source media="(prefers-color-scheme: dark)" srcset="assets/{n}-dark.svg">'
    return f'<picture>{src}<img src="assets/{n}-light.svg"'+(f' width="{w}"' if w else '')+f' alt="{X(alt)}"></picture>'
def readme():
    r=[pic('banner','Daffa: Fullstack Developer, Mobile Developer, DevOps Engineer, Machine Learning Engineer. Bandung, Indonesia'),pic('about',ABOUT_TEXT),pic('stack','Stack: '+', '.join(l for _,l in STACK)),pic('heatmap',f"{D['total']} contributions in the last year, by day"),pic('stats',f"{D['total']} contributions in the last year. Top languages: Python, TypeScript, PHP, Dart")]
    r.append(pic('projects','Projects' if PROJ else 'Projects: coming soon'))
    if PROJ:
        card=lambda p:pic(slug(p),p['name']+': '+p['desc'],None)
        r.append('<p>'+''.join(f'<a href="{X(p["url"])}">{card(p)}</a>' if p.get('url') else card(p) for p in PROJ)+'</p>')
    r.append(f'<p align="center"><a href="mailto:{EMAIL}">'+pic('email','Email '+EMAIL,'280')+'</a></p>')
    r.append(pic('footer','Connection closed.')); return '\n\n'.join(r)+'\n'
md=readme(); open(OUT+'/README.md','w').write(md)
def pane(m,c=None):
    h=re.sub(r'<source media="[^"]*prefers-color-scheme: dark\)" srcset="[^"]*">','',md)
    return f'<main class="{c or m}">'+h.replace('-light.svg',f'-{m}.svg').replace('\n\n<','\n<div></div><')+'</main>'
open(OUT+'/preview.html','w').write('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>README preview</title><style>body{margin:0}main{padding:32px max(16px,calc(50% - 423px))}main img{max-width:100%;vertical-align:top}main div{height:16px}main p{margin:0}@media(min-width:768px) and (max-width:1011px){main{padding-left:calc(100% - 512px)}}/* GitHub sidebar */.dark{background:#0d1117}.dimmed{background:#212830}.light{background:#fff}</style>'+pane('dark','dimmed')+pane('dark')+pane('light')+'</html>')
