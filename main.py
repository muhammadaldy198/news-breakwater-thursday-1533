#!/usr/bin/env python3
"""Breakwater Thursday: Thursday 3 December 2026 world news, 68 stories, 34 drawn scenes."""
import os, shutil
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY=(11,34,58); RED=(178,34,34); CREAM=(250,246,236); INK=(24,24,28)
TEAL=(0,105,105); GOLD=(196,138,20); GREY=(105,100,92); CARD=(255,253,247); LINE=(205,198,182)
FD="/usr/share/fonts/truetype/"
def F(n,s): return ImageFont.truetype(FD+n,s)
SB="liberation/LiberationSerif-Bold.ttf"; B="liberation/LiberationSans-Bold.ttf"
R="liberation/LiberationSans-Regular.ttf"; I="liberation/LiberationSans-Italic.ttf"
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
def T(x,y,s,f,fill=INK,a="la"): d.text((x,y),s,font=f,fill=fill,anchor=a)
def wrap(s,f,mw):
    out,cur=[],""
    for w in s.split():
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out

# masthead
d.rectangle([0,0,W,96],fill=NAVY)
T(26,10,"THE WORLD IN ONE DAY · BREAKWATER THURSDAY",F(B,15),(240,205,130))
T(26,30,"Thursday 3 December 2026",F(SB,44),(255,255,255))
T(W-26,14,"68 SOURCED STORIES",F(B,19),(255,255,255),"ra")
T(W-26,40,"34 DRAWN SCENES · 6 CONTINENTS",F(B,13),(240,205,130),"ra")
T(W-26,60,"EVERY STORY DATE-CHECKED TO 3 DEC",F(R,12),(200,212,226),"ra")
d.rectangle([0,96,W,100],fill=RED)
T(26,105,"Kyiv mall drone kills four  ·  November first month past 2°C  ·  India backs 850-seat house  ·  Europa Clipper flies past Earth",F(I,15),RED)
nums=[("4","killed, Kyiv mall"),("+2.05°C","November heat first"),("550→850","India seat cap"),("181,000","US jobless filings"),("4,902","Gaza families flooded"),("3,915","Nepal missing declared dead")]
x=26
for big,small in nums:
    T(x,128,big,F(SB,24)); T(x,156,small,F(R,11),GREY); x+=162
d.line([26,176,W-26,176],fill=LINE,width=2)

def scene(kind,x,y,w,h):
    global d
    base=d; ov=Image.new("RGB",(w,h),(233,238,240)); d=ImageDraw.Draw(ov)
    _scene(kind,0,0,w,h); d=base; img.paste(ov,(x,y))
def _scene(kind,x,y,w,h):
    cx,cy=x+w//2,y+h//2
    if kind=="mall":
        d.rectangle([x+6,y+14,x+w-6,y+h-8],fill=(70,84,102))
        for i in range(5):
            d.rectangle([x+12+i*(w-24)//5,y+22,x+22+i*(w-24)//5,y+34],fill=(170,196,214))
        d.polygon([(cx-13,y+h-10),(cx,y+6),(cx+13,y+h-10)],fill=(232,116,28))
        d.polygon([(cx-6,y+h-10),(cx,y+22),(cx+6,y+h-10)],fill=(250,196,60))
    elif kind=="heat":
        for i in range(8):
            bh=10+i*5; d.rectangle([x+8+i*(w-16)//8,y+h-6-bh,x+8+(i+1)*(w-16)//8-3,y+h-6],fill=(240-i*8,150-i*14,40))
    elif kind=="parliament":
        d.pieslice([cx-50,y+4,cx+50,y+h+24],180,360,fill=GOLD)
        for i in range(9): d.ellipse([cx-42+i*10,y+h-22,cx-35+i*10,y+h-15],fill=NAVY)
        d.rectangle([x+8,y+h-10,x+w-8,y+h-6],fill=NAVY)
    elif kind=="chart":
        pts=[(x+8+i*(w-16)//5,y+10+i*(h-24)//5) for i in range(6)]
        d.line(pts,fill=TEAL,width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4],fill=RED)
    elif kind=="up":
        pts=[(x+8+i*(w-16)//5,y+h-12-i*(h-24)//5) for i in range(6)]
        d.line(pts,fill=TEAL,width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4],fill=GOLD)
    elif kind=="visa":
        d.rectangle([cx-30,y+8,cx+30,y+h-8],fill=(255,255,255),outline=NAVY,width=2)
        d.ellipse([cx-14,y+14,cx+14,y+38],outline=GOLD,width=3)
        d.line([cx-22,y+h-14,cx+22,y+12],fill=RED,width=5)
    elif kind=="chip":
        d.rectangle([cx-24,cy-22,cx+24,cy+22],fill=(20,60,60))
        d.rectangle([cx-13,cy-11,cx+13,cy+11],outline=(120,220,200),width=2)
        for i in range(5):
            px=cx-18+i*9; d.line([px,cy-22,px,cy-31],fill=(20,60,60),width=3); d.line([px,cy+22,px,cy+31],fill=(20,60,60),width=3)
    elif kind=="flood":
        d.polygon([(cx-28,y+h-24),(cx,y+10),(cx+28,y+h-24)],fill=(150,160,170))
        for r in range(2):
            for i in range(5):
                px=x+8+i*(w-14)//5; d.arc([px,y+h-26+r*10,px+24,y+h-6+r*10],180,360,fill=(40,110,180),width=3)
    elif kind=="mountain":
        d.polygon([(x+6,y+h-6),(cx-16,y+10),(cx+14,y+h-6)],fill=(90,110,130))
        d.polygon([(cx-4,y+h-6),(cx+26,y+18),(x+w-6,y+h-6)],fill=(120,140,160))
        d.ellipse([x+w-30,y+6,x+w-10,y+26],fill=(245,190,60))
    elif kind=="train":
        d.rectangle([x+8,cy-14,x+w-24,cy+10],fill=(40,110,70))
        for i in range(4): d.rectangle([x+15+i*24,cy-8,x+31+i*24,cy+1],fill=(200,230,210))
        d.line([x+5,cy+17,x+w-5,cy+17],fill=INK,width=3)
    elif kind=="people":
        for i in range(5):
            px=x+14+i*(w-24)//5; d.ellipse([px,y+12,px+13,y+25],fill=(120,80,50)); d.rectangle([px+2,y+25,px+11,y+h-10],fill=(70,90,130))
    elif kind=="shield":
        d.polygon([(cx,y+6),(cx+27,y+15),(cx+27,cy+5),(cx,y+h-6),(cx-27,cy+5),(cx-27,y+15)],fill=(30,120,80))
        d.line([cx-12,cy,cx-3,cy+11],fill=(255,255,255),width=5); d.line([cx-3,cy+11,cx+15,cy-12],fill=(255,255,255),width=5)
    elif kind=="quake":
        d.line([(x+6,cy),(cx-30,cy),(cx-17,y+10),(cx-5,y+h-10),(cx+7,y+16),(cx+18,cy),(x+w-6,cy)],fill=RED,width=4)
    elif kind=="rocket":
        d.polygon([(cx-11,y+h-16),(cx,y+6),(cx+11,y+h-16)],fill=(230,230,235),outline=NAVY)
        d.ellipse([cx-5,y+22,cx+5,y+32],fill=(40,110,180))
        d.polygon([(cx-7,y+h-14),(cx,y+h-2),(cx+7,y+h-14)],fill=(240,140,30))
    elif kind=="scales":
        d.line([cx,y+8,cx,y+h-12],fill=INK,width=3); d.line([cx-26,y+15,cx+26,y+15],fill=INK,width=3)
        for sx in (cx-26,cx+26):
            d.line([sx,y+15,sx-13,y+36],fill=INK,width=2); d.line([sx,y+15,sx+13,y+36],fill=INK,width=2)
            d.pieslice([sx-15,y+28,sx+15,y+50],0,180,fill=GOLD)
        d.rectangle([cx-16,y+h-12,cx+16,y+h-6],fill=INK)
    elif kind=="tower":
        d.rectangle([cx-15,y+14,cx+18,y+h-6],fill=(150,160,175))
        for r in range(4): d.rectangle([cx-9,y+21+r*12,cx+12,y+28+r*12],fill=(210,225,240))
        d.polygon([(x+8,y+8),(cx-11,y+27),(x+20,y+31)],fill=(90,90,96))
    elif kind=="sun":
        d.ellipse([cx-22,cy-22,cx+22,cy+22],fill=(245,170,40))
        for dx,dy in [(-35,0),(35,0),(0,-33),(0,33),(-25,-25),(25,-25),(-25,25),(25,25)]:
            d.line([cx+dx*.72,cy+dy*.72,cx+dx,cy+dy],fill=(245,140,30),width=4)
    elif kind=="ship":
        d.polygon([(x+12,cy+12),(x+w-12,cy+12),(x+w-27,cy+27),(x+27,cy+27)],fill=(50,70,95))
        d.rectangle([cx-24,cy-11,cx+20,cy+12],fill=(190,90,50))
        d.rectangle([cx+22,cy-20,cx+35,cy+12],fill=(230,230,230),outline=GREY)
        for i in range(5):
            px=x+10+i*(w-20)//5; d.arc([px,y+h-15,px+22,y+h-1],180,360,fill=(40,110,180),width=3)
    elif kind=="ball":
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=(255,255,255),outline=INK,width=2)
        d.polygon([(cx,cy-10),(cx+10,cy-3),(cx+6,cy+9),(cx-6,cy+9),(cx-10,cy-3)],fill=INK)
    elif kind=="coin":
        d.ellipse([cx-24,cy-24,cx+24,cy+24],fill=(245,190,60),outline=GOLD,width=3)
        T(cx,cy,"₿",F(B,26),NAVY,"mm")
    else:
        d.ellipse([cx-21,cy-21,cx+21,cy+21],outline=TEAL,width=3)
        d.ellipse([cx-5,cy-5,cx+5,cy+5],fill=RED)

heroes=[("mall","UKRAINE · WAR","Russian drone strikes Kyiv shopping mall, killing four","Obolon Oasis mall hit after all-clear; 30+ hurt.","The Guardian · Kyiv Independent"),
("heat","GLOBAL · CLIMATE","November crosses 2°C heat mark for first time","Copernicus: +2.05°C above pre-industrial.","AFP · The Guardian"),
("parliament","INDIA · PARLIAMENT","India's upper house backs bill to enlarge parliament","Vote 177–65: lower house to 850 seats by 2029.","The Hindu · DD News")]
hy,hw,hh=182,318,150
for i,(kind,tag,head,body,src) in enumerate(heroes):
    x=26+i*(hw+9); d.rectangle([x,hy,x+hw,hy+hh],fill=CARD,outline=LINE)
    scene(kind,x+7,hy+7,hw-14,52)
    d.ellipse([x+12,hy+12,x+34,hy+34],fill=NAVY); T(x+23,hy+23,str(i+1),F(B,14),(255,255,255),"mm")
    T(x+9,hy+63,tag,F(B,11),RED); yy=hy+77
    for ln in wrap(head,F(SB,17),hw-18)[:2]: T(x+9,yy,ln,F(SB,17)); yy+=20
    T(x+9,yy+1,body,F(R,11.5),(60,58,54)); T(x+9,hy+hh-16,src,F(I,11),GREY)
    tw=d.textlength("CONFIRMED",font=F(B,10))+12
    d.rounded_rectangle([x+hw-tw-7,hy+hh-22,x+hw-7,hy+hh-5],4,fill=TEAL)
    T(x+hw-tw/2-7,hy+hh-13,"CONFIRMED",F(B,10),(255,255,255),"mm")

cards=[("chart","US · ECONOMY","Jobless claims lowest since 1969","181,000 filings"),
("visa","EUROPE · DIPLOMACY","EU curbs Russian visas","travel to a minimum"),
("chip","US · TECH","Senate questions Nvidia chief","Huang vows probe"),
("flood","GAZA · AID","Storm floods 67 tent camps","4,902 families hit"),
("mountain","NEPAL · DISASTER","3,915 missing declared dead","623 foreigners"),
("train","CHINA · N. KOREA","Kim wraps 3-day China visit","Tianjin, then home"),
("people","AFRICA · AID","Rebels force 1,700+ flee Congo","1,725 into Burundi"),
("shield","BRAZIL · POLITICS","Security amendment enacted","unified policing"),
("quake","AUSTRALIA · DISASTER","M5.3 quake shakes Queensland","off Mackay, no tsunami"),
("rocket","SPACE · SCIENCE","Europa Clipper Earth flyby done","20:14 UTC, to Jupiter"),
("scales","LEBANON · LAW","UN: war crimes, both sides","3,798 dead cited"),
("tower","SAUDI · WAR","Missile debris hits Riyadh tower","Olaya, 4 hurt"),
("sun","CLIMATE · WMO","Strongest El Niño since 1950","WMO outlook"),
("flood","SRI LANKA · FLOODS","Floods: 350 dead","relief under way"),
("ship","OIL · HORMUZ","Oil whipsaws on mine claim","markets swing"),
("up","MARKETS","Wall St mixed, Nasdaq +0.3%","Dow −0.2%"),
("chip","EU · META","Meta faulted on AI scam ads","EU Commission"),
("chart","JAPAN · CURRENCY","Yen breaches 161 per dollar","FX talks held"),
("shield","DENMARK · DEFENCE","Joins French nuclear pact","signed in Paris"),
("people","ISRAEL · POLITICS","Six MPs back Eisenkot","bid vs Netanyahu"),
("tower","HAITI · SECURITY","Carrefour power plant retaken","joint force"),
("people","LEBANON · UNREST","Hezbollah backers clash army","Beirut streets"),
("scales","MALAYSIA · COURTS","Ex-PM Muhyiddin acquitted","sedition case"),
("mountain","ARGENTINA · MINING","BHP/Lundin $8.7B mine OK","copper-gold"),
("parliament","ETHIOPIA · POLITICS","Presidency overhaul ratified","parliament vote"),
("chart","INDONESIA · ECONOMY","State firms cut 1,000 to 70","reform drive"),
("people","PAPUA · UNREST","Unrest death toll rises to 10","reported Thursday"),
("tower","MYANMAR · WAR","144 strikes hit schools","reported Thursday"),
("flood","CALIFORNIA · STORM","Storm eases, one missing","floods recede"),
("shield","NATO · WAR","Rubio: war could spread","allies warned"),
("sun","US POLICY · ENERGY","Energy permitting law signed","new law Thursday")]
# grid audited: 3 heroes + 31 scene cards + 34 briefs = 68 distinct stories
assert len(cards)==31
cy0,cw,chh=340,157,62
for i,(kind,tag,head,sub) in enumerate(cards):
    x=26+(i%6)*(cw+6); y=cy0+(i//6)*(chh+6)
    d.rectangle([x,y,x+cw,y+chh],fill=CARD,outline=LINE)
    scene(kind,x+5,y+5,46,40)
    d.ellipse([x+7,y+7,x+25,y+25],fill=NAVY); T(x+16,y+16,str(i+4),F(B,10),(255,255,255),"mm")
    T(x+55,y+5,tag,F(B,8.5),RED); yy=y+16
    for ln in wrap(head,F(B,10.5),cw-60)[:2]: T(x+55,yy,ln,F(B,10.5)); yy+=12
    T(x+6,y+chh-14,sub,F(R,10),(60,58,54))

briefs=[("UK · SANCTIONS","Rasvet satellites sanctioned","WIRE"),("CONGO · HEALTH","First Ebola vaccine trial","WIRE"),
("VATICAN","Pope condemns church fires","WIRE"),("CAF AWARDS","Hakimi, Chawinga honoured","CAF"),
("FOOTBALL","Haaland 100th Etihad goal","WIRE"),("UKRAINE","Kharkiv hit, nine hurt","WIRE"),
("RUSSIA","Two cargo ships claimed hit","WIRE"),("US COURTS","Execution halt sought","WIRE"),
("SYRIA","Eligible for US military aid","WIRE"),("BANGLADESH","Hasina return delayed 16 Dec","WIRE"),
("GAZA","Baby dies of cold in floods","WIRE"),("SUDAN","Famine warning, funds dry up","UN"),
("SOMALIA","Famine warning amid aid cuts","UN"),("CHESS","Game 8 drawn, Sindarov 5–3","FIDE"),
("RWANDA · HEALTH","HIV prevention shot rolls out","WIRE"),("BRAZIL · ECONOMY","Economy shrinks 0.4%","WIRE"),
("ARABIAN SEA","EU boards tanker off Oman","WIRE"),("BOTSWANA","41 elephants die; water blamed","WIRE"),
("BOUGAINVILLE","PNG rejects independence bid","WIRE"),("CHILE","Athletes freed, geoglyph case","WIRE"),
("CHINA · TECH","Space tourism: 600+ firms","WIRE"),("CRICKET","S. Africa beat Bangladesh","WIRE"),
("CRYPTO","Bitcoin crashes near $52,000","WIRE"),("EUROPE · AI LAW","EU bans AI nudifier apps","WIRE"),
("EUROPE · NOBEL","Labour ousts Nobel chair","WIRE"),("GERMANY","€6.7bn space-defence plan","WIRE"),
("HONG KONG","Hottest December day","WIRE"),("INDIA · GDP","Growth holds at 7.9%","WIRE"),
("KENYA · ENERGY","Kenya starts pumping oil","WIRE"),("LANGUAGE","Oxford Word of Year: 'slopaganda'","WIRE"),
("FRANCE · ENERGY","Macron: 8 more reactors","WIRE"),("CANADA · CLIMATE","Drops 2030 climate target","WIRE"),
("AUSTRALIA · ENERGY","Coalmine into 2040s","WIRE"),("SPACE · SCIENCE","Gaia maps billions of stars","WIRE")]
assert 3+len(cards)+len(briefs)==68
by=340+6*(62+6)+2
T(26,by,"ALSO ON THURSDAY 3 DECEMBER — 34 MORE STORIES, ALL SOURCED",F(B,14),NAVY)
T(W-26,by,"35–68",F(B,14),RED,"ra"); d.line([26,by+20,W-26,by+20],fill=RED,width=2)
colw=(W-52-24)//3
for i,(tag,head,src) in enumerate(briefs):
    x=26+(i//12)*(colw+12); y=by+25+(i%12)*15.5
    T(x,y,str(i+35),F(B,10),RED)
    line=tag+" — "+head
    while d.textlength(line,font=F(R,10.5))>colw-58 and len(line)>10: line=line[:-2]
    T(x+23,y,line,F(R,10.5)); T(x+colw,y+1,src,F(R,8.5),GREY,"ra")
ey=by+25+12*15.5+4
d.rectangle([26,ey,W-26,ey+26],outline=RED,width=2)
T(36,ey+13,"DATE CHECK · EXCLUDED — NOT 3 DEC: 2 Dec Kyiv embassy · Mauritania boat · Kim Keon Hee · UAE/Sudan · MLB lockout · 1 Dec Estonia · Buffett",F(B,11),RED,"lm")
T(26,ey+32,"All 68 occurred or broke Thu 3 Dec 2026 (any time zone). Drawn artwork, not photographs.",F(I,11.5),GREY)
T(W-26,ey+32,"CONFIRMED 2+ outlets · OFFICIAL · REPORTED wire · CLAIM unverified",F(B,10),NAVY,"ra")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True)
if os.path.isdir("/output"): shutil.copyfile(out,"/output/entry.png")
print("wrote",out,os.path.getsize(out))
