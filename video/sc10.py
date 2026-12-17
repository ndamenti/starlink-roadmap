import sys, math; sys.path.insert(0,'/home/claude/v2')
from lib import *
B=lambda i: beat("s10",i)
SRC="Ookla Research · Starlink Mobile technical report · December 2026"
def bars(d,x0,y0,w,rows,vmax,a,t,t0,unit="",bh=54,gap=34,lw=0):
    """rows: (label, value, colour). Horizontal bars with direct value labels."""
    for i,(lab,v,c) in enumerate(rows):
        aa=a*fade(t,t0+i*0.5,1e9,0.5)
        if aa<=0.01: continue
        y=y0+i*(bh+gap); g=ease(clamp((t-(t0+i*0.5))/0.9)); bw=max(w*v/vmax*g,3)
        d.text((x0*SS,(y-24)*SS),lab,font=mono(15),fill=al(TEXT,aa))
        d.rounded_rectangle([x0*SS,y*SS,(x0+bw)*SS,(y+bh)*SS],4*SS,fill=al(c,aa*0.55),outline=al(c,aa),width=2*SS)
        d.text(((x0+bw+16)*SS,(y+bh/2)*SS),f"{v:g}{unit}",font=fnt(30,True),fill=al(TEXT,aa),anchor="lm")
def frame(t):
    im,d=canvas(); b=[B(i) for i in range(6)]; a=fade(t,0.2,1e9,0.5)
    head(d,t,"TODAY'S NETWORK, MEASURED","the first-generation satellites · "+SRC,0.2,1e9)
    def page(i):
        end=b[i+1][0]-0.25 if i<5 else 1e9
        return a*fade(t,b[i][0]-(0.0 if i==0 else 0.15),end,0.45)
    # 0 — what was measured
    p=page(0)
    if p>0.01:
        for i,(v,l1,l2,c) in enumerate([("49","US states","RootMetrics drive tests on T-Mobile",BLUE),("22","markets","background readings from Android phones",AMBER),("~635","satellites","first generation · two shells · 53° and 43°",TEXT)]):
            aa=p*fade(t,0.8+i*1.6,1e9,0.5); x=90+i*590
            panel(d,x,260,x+550,620,aa); d.text(((x+40)*SS,(300)*SS),v,font=fnt(120,True),fill=al(c,aa))
            d.text(((x+40)*SS,470*SS),l1,font=fnt(34,True),fill=al(TEXT,aa)); d.text(((x+40)*SS,530*SS),l2,font=mono(15),fill=al(DIM,aa))
        d.text((90*SS,720*SS),"the first independent, network-level look at the service flying today",font=fnt(28),fill=al(TEXT,p*fade(t,b[0][0]+8.5,1e9,0.6)))
    # 1 — texts and light data
    p=page(1)
    if p>0.01:
        d.text((90*SS,190*SS),"DOES IT WORK?  ·  share of tests that succeeded",font=mono(16,True),fill=al(DIM,p))
        bars(d,90,300,1050,[("Texts delivered · Starlink Mobile",86,AMBER),("Texts delivered · terrestrial 4G",98,BLUE),("Light data test · Starlink Mobile (60–63%)",63,AMBER),("Light data test · terrestrial 4G",93,BLUE)],100,p,t,b[1][0]+0.3,"%")
        sa=p*fade(t,b[1][0]+3.2,1e9,0.5); panel(d,1340,280,1830,560,sa)
        stat(d,1380,320,"MEDIAN TIME TO DELIVER A TEXT","~16 s",AMBER,84,sa)
        d.text((1380*SS,500*SS),"on satellite",font=mono(15),fill=al(DIM,sa))
        d.text((90*SS,720*SS),"amber = satellite   ·   blue = ground network, same tests",font=mono(15),fill=al(DIM,p))
    # 2 — latency
    p=page(2)
    if p>0.01:
        d.text((90*SS,190*SS),"ROUND-TRIP DELAY  ·  median, milliseconds",font=mono(16,True),fill=al(DIM,p))
        bars(d,90,300,1150,[("Starlink Mobile",210,AMBER),("Roaming on another operator's ground network",152,BLUE),("T-Mobile's own 4G",79,BLUE)],240,p,t,b[2][0]+0.3," ms",bh=64,gap=44)
        d.text((90*SS,700*SS),"most of the gap is routing on the ground, not the trip to orbit",font=fnt(26),fill=al(TEXT,p*fade(t,b[2][0]+5.0,1e9,0.6)))
        d.text((90*SS,750*SS),"traffic exits at a handful of gateways · content served a median 1,620 km away",font=mono(15),fill=al(DIM,p*fade(t,b[2][0]+6.0,1e9,0.6)))
    # 3 — filling up
    p=page(3)
    if p>0.01:
        d.text((90*SS,190*SS),"UNITED STATES  ·  strong readings at the best signal quality, by half-year",font=mono(16,True),fill=al(DIM,p))
        bars(d,90,290,760,[("First half 2025",78,GREEN),("Second half 2025",75,GREEN),("First half 2026",64,AMBER),("Second half 2026 · to mid-November",53,RED)],100,p,t,b[3][0]+0.4,"%",bh=48,gap=36)
        sa=p*fade(t,b[3][0]+8.0,1e9,0.5); panel(d,1080,270,1830,600,sa)
        d.text((1120*SS,300*SS),"DAY vs NIGHT",font=mono(15,True),fill=al(TEXT,sa))
        d.text((1120*SS,350*SS),"by day",font=mono(15),fill=al(DIM,sa)); d.text((1120*SS,376*SS),"77%  →  50%",font=fnt(52,True),fill=al(RED,sa))
        d.text((1120*SS,468*SS),"at night",font=mono(15),fill=al(DIM,sa)); d.text((1120*SS,494*SS),"80%  →  71%",font=fnt(52,True),fill=al(AMBER,sa))
        d.text((1470*SS,572*SS),"before Oct 2025 → Jun–Nov 2026",font=mono(13),fill=al(DIM,sa))
        d.text((90*SS,700*SS),"a shared beam, with traffic arriving",font=fnt(28),fill=al(TEXT,p*fade(t,b[3][0]+12.0,1e9,0.6)))
    # 4 — latitude
    p=page(4)
    if p>0.01:
        d.text((90*SS,190*SS),"SATELLITES AT LEAST 25° ABOVE THE HORIZON  ·  average, by latitude",font=mono(16,True),fill=al(DIM,p))
        bars(d,90,300,1000,[("Equator",1.5,AMBER),("40° latitude",3.5,GREEN),("56° north",1.2,AMBER)],4.0,p,t,b[4][0]+0.3,"",bh=60,gap=44)
        na=p*fade(t,b[4][0]+6.5,1e9,0.5)
        d.text((90*SS,(300+3*104-24)*SS),"Beyond ~60°",font=mono(15),fill=al(TEXT,na)); d.text((90*SS,(300+3*104+4)*SS),"none",font=fnt(40,True),fill=al(RED,na))
        d.text((1250*SS,330*SS),"two shells, inclined\n53° and 43°:\ncoverage is thickest\nnear 40° and thins\ntoward the equator\nand the poles",font=fnt(26),fill=al(DIM,p*fade(t,b[4][0]+2.0,1e9,0.6)),spacing=10*SS)
    # 5 — so what
    p=page(5)
    if p>0.01:
        d.text((90*SS,330*SS),"Real — and narrow.",font=fnt(84,True),fill=al(TEXT,p))
        d.text((94*SS,470*SS),"texts and light data, outdoors",font=fnt(40),fill=al(AMBER,p*fade(t,b[5][0]+2.5,1e9,0.6)))
        d.text((94*SS,600*SS),"the rest of this film is about the network meant to replace it",font=fnt(30),fill=al(DIM,p*fade(t,b[5][0]+5.0,1e9,0.6)))
    return out(im)
if __name__=="__main__": render_range(frame,"s10",float(sys.argv[1]),float(sys.argv[2]))
