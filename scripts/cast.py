"""Extra characters. Use with: from toon import *; from cast import *   then char(c,'int',...) or char(c,'rec',...).
To add one: hairback, hair and body functions plus an entry in C, all drawn around x=100 with the head centre at (100,110)."""
from toon import *
# ---------------- new characters
def int_back(c): path(c,'M52 118Q44 48 100 46Q156 48 148 118L152 152Q134 162 128 150L72 150Q66 162 48 152Z'); fl(c,'#1D1420',1,'#0C070E')
def int_hair(c):
    path(c,'M60 104Q58 54 104 54Q142 56 141 104Q134 78 112 72Q92 92 60 104Z'); fl(c,'#1D1420',1,'#0C070E'); path(c,'M74 72Q88 60 104 60'); st(c,'#4A3550',3)
    for g in(-1,1): el(c,100+g*40,134,4.5,4.5); fl(c,'#F0C04A',1,'#B5831B')
def int_body(c):
    rr(c,86,140,28,44,6); fl(c,'#A9704A',1,'#7A4A2C')
    rr(c,72,164,56,170,16); fl(c,'#7A2F68',1,'#4E1B42'); path(c,'M84 164H116L100 208Z'); fl(c,'#FBEBD2'); path(c,'M84 164L78 184L100 214L122 184L116 164L100 206Z'); fl(c,'#8E3B7A',1,'#4E1B42'); el(c,100,226,2.6,2.6); fl(c,'#F0C04A'); rr(c,109,206,13,9,1.5); fl(c,'#FFFFFF',1,'#C9CEDA',1)
def rec_back(c):
    for a in range(0,360,30): el(c,100+44*math.cos(math.radians(a)),104+44*math.sin(math.radians(a)),17,17); fl(c,'#C95A22')
def rec_hair(c):
    for x,y,r in((68,82,16),(84,70,17),(102,66,17),(120,72,16),(133,86,14)): el(c,x,y,r,r*.85); fl(c,'#E0702F')
    path(c,'M56 112Q54 48 100 46Q146 48 144 112'); st(c,'#3B3F4C',5); el(c,56,116,8,11); fl(c,'#3B3F4C'); path(c,'M56 124Q58 146 82 148'); st(c,'#3B3F4C',3); el(c,84,148,4,3); fl(c,'#3B3F4C')
def rec_body(c): rr(c,72,164,56,170,18); fl(c,'#E0A526',1,'#A67512'); path(c,'M86 164H114L100 190Z'); fl(c,'#FFFFFF'); c.move_to(100,190); c.line_to(100,300); st(c,'#A67512',2)
C['int']=dict(o=(100,252),neck=(100,162),sh=((80,180),(120,180)),sleeve='#7A2F68',dark='#4E1B42',skin='#A9704A',sk2='#7A4A2C',iris='#2A1710',eyes=((86,110),(114,110)),er=(11,13),pr=7,brow=92,browc='#1D1420',mouth=(100,142),mw=11,cheek=((74,128),(126,128)),aw=15,nose=(100,125),head=(100,110,40,47),hairback=int_back,hair=int_hair,bodyfn=int_body,lip='#5E1F24')
C['rec']=dict(o=(100,252),neck=(100,162),sh=((80,180),(120,180)),sleeve='#E0A526',dark='#A67512',skin='#F8D3B4',sk2='#D9A07A',iris='#4B7A58',eyes=((86,110),(114,110)),er=(11,12),pr=7,brow=93,browc='#A8461A',mouth=(100,140),mw=11,cheek=((74,128),(126,128)),aw=15,nose=(100,124),head=(100,110,40,45),hairback=rec_back,hair=rec_hair,bodyfn=rec_body)
