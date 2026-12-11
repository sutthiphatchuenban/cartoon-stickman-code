"""Layered field clothes and millinery; head pieces never replace the head."""
import math
from .core import mix, shade
from .ensemble_book import BOOTHS, PARTS
from .ensemble_goods import PAPER, BRASS, WOOD
from .vignette_motion import frame, duration


# Milliner's cutting patterns in head units. The last edge runs across the hairline.
HATS=(
    ((-.89,-.53),(-.74,-1.03),(-.44,-1.32),(.03,-1.22),(.63,-1.35),(.79,-.67),(.46,-.53)),
    ((-1.22,-.56),(-.96,-.76),(-.52,-1.19),(.17,-1.43),(.65,-.99),(1.24,-.58),(.97,-.50)),
    ((-.9,-.60),(-.9,-1.10),(-1.27,-1.34),(-.72,-1.44),(-.14,-1.06),(.56,-1.01),(.86,-.59)),
    ((-.99,.16),(-1.09,-.63),(-.58,-1.19),(.13,-1.25),(.86,-.91),(1.06,.27),(.86,.43),(.64,-.52),(-.55,-.67)),
    ((-.92,-.42),(-1.10,-.91),(-.63,-1.26),(-.32,-1.17),(.11,-1.31),(.53,-1.14),(.87,-.82),(.78,-.60)),
    ((-.98,-.53),(-.62,-1.03),(-.06,-1.14),(.85,-.83),(1.12,-.97),(1.0,-.55),(1.15,-.27),(.73,-.47)),
    ((-1.05,-.56),(-.73,-.78),(-.65,-1.40),(.37,-1.49),(.61,-.87),(1.11,-.74),(.94,-.57)),
    ((-1.19,-.52),(-1.11,-.75),(-.66,-.83),(-.45,-1.17),(.40,-1.13),(.67,-.80),(1.25,-.68),(1.13,-.54)),
    ((-.90,-.55),(-.94,-1.13),(-.48,-1.07),(-.64,-1.58),(-.04,-1.23),(.25,-1.54),(.48,-1.06),(.84,-.70)),
    ((-.93,-.62),(-.72,-1.02),(-.17,-1.25),(.58,-1.14),(.78,-.88),(1.24,-.74),(.83,-.61)),
    ((-1.30,-.46),(-1.19,-.67),(-.69,-.87),(-.48,-1.23),(.20,-1.29),(.65,-.91),(1.30,-.89),(1.24,-.64)),
    ((-.90,-.51),(-1.10,-1.05),(-.68,-1.31),(-.28,-1.30),(.15,-1.10),(.72,-1.12),(.85,-.62)),
    ((-.91,-.56),(-.69,-1.07),(-.23,-1.37),(.22,-1.18),(.66,-1.20),(.88,-.71),(.70,-.50)),
    ((-.93,-.53),(-.67,-1.08),(-.11,-1.37),(.52,-1.26),(1.15,-.85),(1.24,-.29),(.90,-.57),(.54,-.74)),
    ((-.96,-.53),(-.77,-1.08),(.30,-1.27),(.72,-1.02),(.88,-.87),(1.23,-.76),(.91,-.62)),
    ((-.91,-.51),(-1.10,-.94),(-1.02,-1.14),(-.30,-1.05),(.39,-1.32),(.68,-1.12),(.90,-.62)),
    ((-.94,-.64),(-.68,-.84),(-.43,-1.33),(.25,-1.37),(.69,-.88),(1.03,-.74),(.78,-.62)),
    ((-1.0,-.52),(-1.17,-1.10),(-1.37,-1.17),(-.97,-1.45),(-.42,-1.24),(-.07,-1.44),(.38,-1.17),(.84,-.76)),
    ((-.92,-.50),(-.95,-.89),(-.58,-1.16),(.38,-1.18),(.77,-.94),(.86,-.66),(.62,-.52)),
    ((-.92,-.60),(-.77,-1.16),(-.23,-1.27),(.27,-1.55),(.41,-1.21),(.73,-1.07),(.84,-.68)),
)


def hat(p,s):
    i,j=s["ensemble"]; shape=HATS[j]; dye=s["ensemble_dye"]
    felt=s["top_col"]; brim=s["ensemble_trim"]
    if j in (3,4,11,15):  # scarf ends below the ear, outside the facial disk
        p.poly([(-.9,-.83),(-.77,-.51),(-.98,.31),(-.91,.73),(-1.15,.59),(-1.22,.81),(-1.19,.04)],dye)
    p.poly(shape,felt,shade=.45)
    p.poly([(-.89,-.68),(-.30,-.86),(.33,-.91),(.79,-.83),(.78,-.65),(.20,-.73),(-.39,-.68),(-.86,-.54)],brim)
    if j in (1,7,10,16):  # stitched straw courses
        for n in range(3):
            y=-.92-n*.08
            p.line([(-.49+n*.08,y),(-.19,y-.06),(.35-n*.04,y-.03)],PAPER,.025,smooth_=True)
    elif j in (0,5,12,17):
        x=-.60
        for n in range(3):
            p.poly([(x,-.74),(x-.28+.14*n,-1.05-.12*(1-n%2)),(x+.06,-.95),(x+.07,-.76)],brim if n==1 else dye)
        p.circ(x,-.77,.079,BRASS)
    elif j in (2,8,13,19):
        x,y=shape[3 if j!=13 else 5]
        p.line([(x,y),(x-.04,y+.17)],PAPER,.035)
        p.circ(x-.04,y+.21,.096,brim)
    elif j in (6,9,14,18):
        p.rect(-.46,-.88,.27,.15,BRASS);p.rect(-.40,-.845,.15,.075,felt,False)
    else:
        for n in range(3):p.line([(-.66+n*.17,-.94),(-.47+n*.16,-1.10)],brim,.035)
    if j==0:  # rolled rehearsal script tucked into the brim
        p.poly([(.48,-.80),(.60,-1.30),(.80,-1.22),(.64,-.77)],PAPER)
        p.ell(.70,-1.26,.105,.047,WOOD)
    elif j==1:
        for n in range(3):
            x=.69+n*.14
            p.line([(x,-.60),(x+.07,-.41+n*.06)],WOOD,.031)
            p.poly([(x-.02,-.40+n*.06),(x+.14,-.43+n*.06),(x+.18,-.21+n*.06),(x,-.18+n*.06)],PAPER)
    elif j==2:
        p.poly([(-.81,-.86),(-1.38,-1.03),(-1.64,-.92),(-1.47,-.86),(-1.64,-.71),(-1.24,-.76)],dye)
    elif j==5:  # chalk and ruler carried behind the tie
        p.poly([(.60,-.79),(.62,-1.41),(.83,-1.37),(.77,-.78)],PAPER)
        for n in range(3):p.line([(.63,-1.29+n*.12),(.72,-1.28+n*.12)],WOOD,.026)
    elif j==6:
        p.poly([(-.55,-1.33),(-.57,-1.70),(-.39,-1.61),(-.23,-1.71),(-.20,-1.38)],PAPER)
    elif j==7:
        p.poly([(-.74,-1.18),(-.64,-1.42),(.54,-1.35),(.68,-1.08)],brim)
        p.ell(-.67,-1.29,.17,.15,WOOD);p.ell(-.67,-1.29,.08,.07,PAPER)
        for x in (-.26,.26):p.line([(x,-1.39),(x+.08,-1.12)],felt,.08)
    elif j==8:
        for x,y in ((-.62,-1.55),(.24,-1.51),(-.92,-1.11)):
            p.circ(x,y,.082,BRASS)
    elif j==9:
        for x in (-.37,.11):
            p.ell(x,-.86,.236,.191,WOOD);p.ell(x,-.86,.163,.126,(149,185,173))
            p.line([(x-.07,-.84),(x+.04,-.94)],PAPER,.032)
    elif j==10:
        for n in range(3):
            x=.58+.16*n;y=-.88+.06*n
            for dx,dy in ((-.07,0),(0,-.08),(.07,0),(0,.08)):p.ell(x+dx,y+dy,.085,.075,PAPER)
            p.circ(x,y,.047,BRASS)
    elif j==11:
        p.curve([(-.71,-.79),(-1.18,-1.25),(-1.40,-1.09),(-1.21,-.78),(-.83,-.69)],brim)
        p.curve([(-.73,-.78),(-.78,-1.17),(-.64,-1.43),(-.49,-1.10),(-.63,-.79)],dye)
    elif j==12:
        for x in (-.73,.65):
            p.line([(x,-.80),(x*1.35,-.34),(x*1.42,.09)],brim,.047)
            p.poly([(x*1.42-.08,.07),(x*1.42+.07,.07),(x*1.42+.12,.30),(x*1.42-.09,.30)],felt)
    elif j==14:
        p.poly([(.39,-.80),(.52,-1.39),(.83,-1.29),(.68,-.80)],PAPER)
        p.line([(.53,-1.34),(.63,-1.10),(.81,-1.24)],WOOD,.029)
    elif j==15:
        p.poly([(-.76,-.85),(-.78,-1.19),(-.50,-1.09),(-.37,-1.13),(-.38,-.88)],brim)
        for n in range(4):p.line([(-.72+n*.089,-1.06),(-.76+n*.089,-.97)],felt,.027)
    elif j==16:
        p.line([(-.72,-.83),(-1.19,-.84),(-1.21,-.48)],WOOD,.054)
        p.ell(-1.21,-.36,.16,.17,BRASS);p.ell(-1.21,-.36,.109,.117,(164,191,180))
    elif j==18:
        for n in range(4):
            p.ell(-.55+n*.16,-.95-.045*(n%2),.12,.10,brim,shade=.45)


def garment(p,A,s,view):
    i,j=s["ensemble"]; w=A["wid"]; y=A["sh"]; h=A["hem"]
    dye=s["ensemble_dye"]; linen=s["ensemble_trim"]; edge=shade(dye,.65)
    cut=(i+3*j)%10
    c=p.c;c.save();c.translate(0,y);c.scale(w,(h-y))
    poly,line=p.poly,p.line
    uniform=s["workwear"]
    if uniform=="slicker":
        p.curve([(-.27,-.11),(-.95,.00),(-1.33,.50),(-1.17,.60),(-.49,.52),
                 (.03,.58),(.89,.46),(1.24,.39),(.89,.02),(.31,-.11)],dye,shade=.9)
        p.line([(-1.19,.51),(-.60,.45),(0,.50),(.69,.41),(1.12,.34)],linen,.048,smooth_=True)
        if view=="front":
            for yy in (.64,.83):p.rect(-.22,yy,.44,.055,edge,r=.025);p.circ(.12,yy+.026,.046,BRASS)
    elif uniform=="galley":
        if view=="front":
            poly([(-.42,-.01),(-.30,.26),(.30,.26),(.43,-.01),(.55,.02),(.43,.39),
                  (.62,1.10),(-.68,1.10),(-.43,.37),(-.54,.02)],linen,shade=.75)
            for x in (-.43,-.32,.29,.40):line([(x,.55),(x*1.25,1.06)],dye,.030)
            p.curve([(-.23,.56),(.23,.56),(.19,.74),(.02,.81),(-.19,.74)],s["top_col"])
        else:
            for side in (-1,1):line([(side*.48,0),(-side*.65,.62)],linen,.10)
        p.rect(-.99,.43,1.98,.081,dye)
    elif uniform=="deck":
        for side in (-1,1):
            poly([(side*.23,-.06),(side*.84,-.02),(side*1.05,.20),(side*.86,.78),
                  (side*.25,.85),(side*.13,.54)],dye,shade=.9)
            for yy in (.22,.48):line([(side*.33,yy+.03),(side*.84,yy)],linen,.065)
        for yy in (.61,.74):
            p.rect(-.78,yy,1.56,.055,edge);p.rect(-.10,yy-.012,.20,.079,BRASS)
    elif uniform=="atelier":
        if view=="front":
            for side in (-1,1):
                poly([(side*.84,0),(side*.33,-.04),(side*.09,.36),(side*.07,.76),
                      (side*.36,.91),(side*.93,.71)],dye,shade=.9)
            for n in range(3):p.circ(.11,.40+n*.14,.043,BRASS)
            p.line([(.17,.48),(.39,.65),(.67,.52)],linen,.033,smooth_=True)
            p.rect(.46,.48,.34,.075,edge)
        else:
            p.curve([(-.83,.08),(0,.16),(.84,.08),(.81,.65),(0,.86),(-.85,.64)],dye)
    elif uniform=="stage":
        for side in (-1,1):
            poly([(side*.12,-.06),(side*.89,-.04),(side*1.16,.22),(side*.88,.37),
                  (side*.67,.23),(side*.47,.65),(side*.13,.79),(side*.26,.30)],dye,shade=.85)
            line([(side*.83,.05),(side*.59,.31),(side*.43,.56),(side*.20,.70)],linen,.055,smooth_=True)
        if view=="front":
            for n in range(3):
                yy=.19+n*.12;line([(-.32,yy),(-.05,yy+.06),(.30,yy)],linen,.035,smooth_=True)
        p.rect(-.95,.87,1.9,.13,linen)
    elif uniform=="field":
        for side in (-1,1):
            line([(side*.69,-.02),(side*.44,.39)],dye,.15)
        p.curve([(-.53,.29),(.53,.29),(.58,.51),(.90,.91),(.60,1.07),
                 (0,.99),(-.75,1.05),(-.85,.90),(-.55,.49)],dye,shade=.95)
        if view=="front":
            p.rect(-.36,.41,.72,.24,linen,r=.04)
            for x in (-.51,.51):p.circ(x,.31,.05,BRASS)
        line([(-.72,.92),(-.44,.80),(-.33,.70)],edge,.05)
    elif view=="back":
        line([(0,.03),(0,.47),(.02,.92)],edge,.034)
        line([(-.81,.10),(0,.22),(.81,.10)],linen,.055,smooth_=True)
    elif cut==0:  # overlapping scallops
        for n in range(5):
            x=-1.05+n*.41
            p.curve([(x,.35),(x+.41,.35),(x+.50,.92),(x+.29,1.15),(x,1.01)],dye if n%2 else linen)
    elif cut==1:
        for side in (-1,1):
            poly([(side*.45,-.03),(side*.93,.03),(side*.89,.86),(side*.39,1.04),(side*.13,.68)],linen)
            for n in range(3):line([(side*.40,.35+n*.17),(side*.73,.27+n*.17)],edge,.025)
    elif cut==2:
        poly([(-.47,-.02),(-.34,.31),(.35,.31),(.47,-.02),(.61,.02),(.45,.49),(.81,1.19),(-.80,1.08),(-.47,.45),(-.61,.02)],linen)
        p.rect(-.32,.62,.58,.22,dye)
    elif cut==3:
        for side in (-1,1):
            poly([(side*.06,.51),(side*.86,.45),(side*1.11,1.20),(side*.43,1.27),(side*.14,.96)],dye)
            line([(side*.64,.61),(side*.82,1.11)],linen,.045)
    elif cut==4:
        poly([(-.68,.02),(.60,.02),(.55,.41),(.84,1.14),(-.48,1.22),(-.63,.67)],linen)
        line([(-.48,.86),(-.12,.64),(.11,.76),(.40,.47)],edge,.040)
        for x,y0 in ((-.48,.86),(.40,.47)):p.circ(x,y0,.055,BRASS)
    elif cut==5:
        for n in range(3):
            yy=.12+n*.13
            poly([(-.89,yy),(-.48,yy-.09),(.49,yy-.09),(.95,yy),(.58,yy+.15),(0,yy+.23),(-.60,yy+.13)],linen if n%2 else dye)
    elif cut==6:
        poly([(-1.01,.07),(-.40,-.06),(.99,.50),(1.13,1.15),(.56,1.0),(.30,.72),(-1.08,.32)],linen)
        line([(-.79,.15),(.56,.61),(.89,.97)],dye,.053)
    elif cut==7:
        poly([(-.88,.39),(.88,.39),(1.07,.95),(.24,1.16),(-.93,.98)],linen)
        for n in range(4):line([(-.62+n*.33,.47),(-.69+n*.40,.94)],dye,.042)
    elif cut==8:
        line([(-.67,0),(.49,.69)],WOOD,.13)
        poly([(.08,.58),(.84,.46),(1.12,.95),(.32,1.11)],WOOD)
        poly([(.06,.57),(.83,.45),(.74,.69),(.46,.79)],linen)
    else:
        for n in range(4):
            x=-1+n*.5
            poly([(x,.58),(x+.53,.58),(x+.38,1.14+.09*(n%2))],linen if n%2 else dye)
        p.rect(-.98,.50,1.97,.115,edge)
    c.restore()


def luggage(p,A,s):
    i,j=s["ensemble"]; y=A["sh"]; dye=s["ensemble_dye"]
    if j in (2,7,14):  # rolled overnight mat
        for n in range(2 if j==7 else 1):
            x=-.94-n*.20
            p.poly([(x-.14,y-.34),(x+.16,y-.43),(x+.46,y+.83),(x+.16,y+.92)],WOOD)
            p.ell(x+.01,y-.37,.17,.075,PAPER)
            p.line([(x-.04,y+.13),(x+.27,y+.05)],dye,.08)
    elif j in (1,9,16):  # partitioned pannier
        p.poly([(-1.12,y+.29),(-.49,y+.20),(-.38,y+1.12),(-.96,y+1.13)],WOOD)
        for n in range(3):
            yy=y+.44+n*.18;p.line([(-1.02,yy),(-.51,yy-.055)],PAPER,.038)
    elif j in (6,8,12):  # little theatre banner carried behind the shoulder
        p.line([(-.68,y+1.12),(-1.22,y-.52)],WOOD,.058)
        p.poly([(-1.22,y-.52),(-1.65,y-.36),(-1.47,y-.24),(-1.56,y-.06),(-1.11,y-.20)],dye)


_FACE_SALTS={key:n for n,keys in (
    (1,"shadow_booth_auctioneer pleat_tent_appraiser moon_bakery_regular reed_recital_inspector reed_recital_newcomer shell_exchange_regular bell_walk_appraiser map_fold_porter button_inn_hawker button_inn_daytripper bottle_orchestra_understudy bottle_orchestra_daytripper mask_wagon_understudy mask_wagon_gossip thread_archive_courier tea_crossing_understudy tea_crossing_appraiser pinwheel_fair_latecomer pinwheel_fair_stowaway pinwheel_fair_inspector comet_laundry_stowaway comet_laundry_newcomer pear_auction_busker pear_auction_prankster clock_caravan_regular sieve_kitchen_porter sieve_kitchen_daytripper snail_toll_hawker snail_toll_elder snail_toll_host tassel_stage_hawker tassel_stage_elder tassel_stage_daytripper tassel_stage_prankster fog_camp_understudy wax_studio_busker wax_studio_courier mirror_barge_apprentice mirror_barge_busker shadow_booth_inspector cloud_ferry_busker cloud_ferry_debtor rain_post_debtor moon_bakery_sleepwalker kite_stop_inspector bell_walk_busker bell_walk_prankster button_inn_debtor mask_wagon_inspector comet_laundry_hawker pear_auction_understudy brush_alley_apprentice clock_caravan_host sieve_kitchen_inspector tassel_stage_gossip fog_camp_elder fog_camp_appraiser"),
    (2,"mask_wagon_daytripper echo_hostel_gossip moon_bakery_appraiser dumpling_cart_gossip tea_crossing_auctioneer comet_laundry_busker clock_caravan_gossip tassel_stage_latecomer"),(3,"snow_mail_host map_fold_host")
) for key in keys.split()}


def ready(A,s,t,ph):
    i,j=s["ensemble"]
    score=s.get("ensemble_score",i)
    p=frame(score,j,t+duration(score,j)*(.20+.035*(i%7)),A,ph)
    if i in (30,31):
        u=math.sin(t*(1.4 if i==30 else 2.9))
        if i==30:
            p.update(l=(-.72+.16*u,A["sh"]+.55),r=(.71+.20*u,A["sh"]+.49+.14*u),
                     head_rot=.12*u,hip_roll=.11*u)
        else:
            width=.65+.26*u
            p.update(l=(-width,A["sh"]+.63-.10*u),r=(width,A["sh"]+.64+.11*u),
                     bob=.12+.08*u,hip_roll=-.09*u)
        p["dual_grip"]=True
    return p


# Main cloth, second fabric, facing/thread, trousers. The booth's sign colour is
# an accent, not a dye bath for every garment worn by its twenty occupants.
SWATCHES=(
    ((30,77,125),(215,166,63),(255,234,184),(37,48,66)),
    ((168,48,59),(37,89,101),(242,203,146),(50,56,73)),
    ((235,219,185),(49,103,145),(185,62,55),(55,68,85)),
    ((38,130,113),(235,215,164),(119,52,81),(50,63,72)),
    ((104,64,134),(238,175,95),(235,213,218),(59,48,83)),
    ((221,149,47),(52,76,101),(247,222,151),(64,74,89)),
    ((68,93,64),(211,180,125),(237,226,194),(65,64,57)),
    ((87,156,182),(142,58,74),(236,216,156),(42,71,91)),
    ((186,83,56),(225,198,154),(57,108,116),(59,59,64)),
    ((219,178,188),(64,86,120),(251,220,154),(87,63,82)),
    ((48,57,79),(187,143,72),(237,219,189),(104,104,121)),
    ((157,188,153),(48,101,93),(249,206,125),(72,76,91)),
)

# Members actually working at a booth wear its work clothes. Visitors keep
# their travelling or everyday clothes rather than dressing as the operator.
TRADES=("stage","deck","atelier","slicker","galley","stage","deck","field",
        "stage","atelier","atelier","stage","galley","slicker","stage","atelier",
        "deck","field","atelier","field","field","atelier","atelier","galley",
        "field","stage","slicker","atelier","deck","stage","atelier","stage")
ROLE_TOP=("tee","farmer","hoodie","jacket","cardigan","shirt","suit","tank","blouse","coat",
          "tee","sabai","dress","shirt","jacket","farmer","suit","blouse","cardigan","hoodie")
HEADWEAR=(None,"straw",None,"beanie",None,"headband","milliner","cloth","milliner",None,
          "cap",None,"flower",None,"cap",None,None,"milliner",None,None)

def install(register,registry):
    hair=("side","crew","braid","bob","grey_bun","short","wavy","messy","curly","shaved",
          "pigtails","long","bun","long_fringe","ponytail","bald","topknot","spiky","braid","bob")
    for i,j,key,label,dye in (
        [(i,j,b.key+"_"+role,title+" · "+b.title,b.dye)
         for i,b in enumerate(BOOTHS) for j,(role,title,_,_) in enumerate(PARTS)]
        +[(30,0,"panorama_roller","คนหมุนภาพพาโนรามา",(77,126,133)),
          (31,12,"concertina_landlady","เจ้าของบ้านหีบเพลง",(146,96,109))]):
        actor="ensemble_"+key
        if actor in registry:
            raise ValueError(f"duplicate ensemble member: {actor}")
        face=actor+(f"~{_FACE_SALTS[key]}" if key in _FACE_SALTS else "")
        age=("elder" if j==4 else "teen" if j in (0,5) else "child" if j==10 and i%2 else "adult")
        main,second,trim,lower=SWATCHES[(5*i+7*j+i//4+j//6)%len(SWATCHES)]
        uniform=TRADES[i] if j in (0,1,5,7,9,12,16) or i>=30 else "personal"
        head=HEADWEAR[j]
        if j in (0,5,9):
            head={"galley":"cloth","field":"straw","deck":"beanie","slicker":"hood",
                  "atelier":None,"stage":"milliner"}[uniform]
        top=ROLE_TOP[j]
        score=(9 if i==30 else 5 if i==31 else i)
        register(actor,label,["ensemble",BOOTHS[score].key,PARTS[j][0]],face_id=face,
                 ensemble=(i,j),ensemble_score=score,ensemble_dye=mix(second,dye,.12),
                 ensemble_trim=trim,workwear=uniform,milliner=head=="milliner",
                 hat=None if head=="milliner" else head,hat_col=second,age=age,
                 build=("normal","chubby","thin","big")[(i+3*j)%4],hair=hair[(j+3*i)%len(hair)],
                 hair_col=("dark","brown","black","grey","red")[(i*3+j)%5],
                 torso=.90+.045*((i+2*j)%5),legs=.90+.055*((3*i+j)%5),
                 top=top,top_col=main,inner_col=trim,sash_col=second,tie_col=second,
                 bottom=("pants","sarong","shorts","longskirt")[(i//2+j)%4],
                 bottom_col=lower,pattern_col=trim,shoes="sandal" if j%3 else "black",
                 small_goods=age=="child")
