"""The story atlas: sixty locations, each staged around a different practical landmark."""
import math
import random
from .core import Pen, mix, shade, TAU
from . import set_paint as art
from . import atlas_paint as stage

INK=(48,58,65); IRON=(91,112,123); WOOD=(143,103,71); CLAY=(179,112,83)
GOLD=(215,164,85); PAPER=(235,220,183); TEAL=(85,152,150); GLASS=(157,202,205)
MOSS=(105,143,96); PLUM=(146,103,135); ROSE=(196,132,129)

# Thai place name, terrain, floor, hero landmark x/height, companion/x/height.
# The open acting mark is on the other side of the landmark, not in its footprint.
SITES=(
 ("balloon_post","ไปรษณีย์บอลลูน","cloud",665,515,480,"sign_wood",1500,140),
 ("kite_port","ท่าผูกว่าวยักษ์","coast",636,1380,465,"fishing_net",282,123),
 ("parachute_loft","ห้องพับร่มชูชีพ","hangar",647,530,408,"suitcase",1550,100),
 ("cloud_ferry","ชานพักเรือเมฆ","cloud",628,1380,388,"bench_bamboo",291,118),
 ("pigeon_loft","หอนกส่งจดหมาย","roof",666,510,418,"basket_bamboo",1440,108),
 ("airship_dock","อู่จอดเรือเหาะ","hangar",630,1410,470,"rope_coil",420,70),
 ("wind_tunnel","ห้องทดสอบกระแสลม","lab",646,525,410,"school_desk",1500,129),
 ("cable_gondola","สถานีตู้โดยสารข้ามเหว","mesa",641,1450,393,"sign_wood",330,135),
 ("roof_apiary","ลานเลี้ยงผึ้งบนดาดฟ้า","roof",680,445,330,"flower_pot",1500,106),
 ("solar_kitchen","ครัวกระจกสุริยะ","mesa",656,1460,389,"rice_pot",430,103),
 ("kelp_farm","ฟาร์มสาหร่ายใต้ทะเล","sea",655,1300,419,"rock",310,149),
 ("bathysphere","สถานีลูกบอลดำน้ำ","dock",665,510,420,"chain_hanging",1570,154),
 ("jelly_gallery","อุโมงค์แมงกะพรุน","lab",655,1350,436,"stool_plastic",340,102),
 ("whale_fall","ลานซากกระดูกวาฬ","sea",650,560,397,"boulder_moss",1530,94),
 ("tide_calendar","ลานอ่านปฏิทินน้ำขึ้น","coast",668,1430,380,"pier",320,201),
 ("pearl_barges","แพคัดไข่มุก","dock",648,480,341,"bucket",1460,98),
 ("wave_organ","ลานออร์แกนคลื่น","coast",664,1430,460,"bench_bamboo",335,103),
 ("mangrove_walk","ทางเดินเหนือรากโกงกาง","wetland",652,485,441,"boat_wood",1560,120),
 ("coracle_yard","อู่สานเรือกระด้ง","dock",647,1390,357,"woodpile",290,135),
 ("flood_archive","ห้องจดหมายเหนือน้ำ","wetland",659,473,423,"water_jar",1510,124),
 ("salt_cathedral","โถงผลึกเกลือ","cave",662,1460,486,"rocks_small",307,105),
 ("root_library","ห้องสมุดในโพรงรากไม้","cave",647,525,411,"stool_plastic",1580,95),
 ("lava_tube","ทางสำรวจท่อลาวาเย็น","cave",659,1375,450,"oil_lamp",370,110),
 ("listening_well","บ่อฟังเสียงใต้พิภพ","garden",657,497,385,"rope_coil",1510,68),
 ("mushroom_press","โรงพิมพ์สปอร์เห็ด","micro",641,1420,390,"fern",300,148),
 ("amber_vault","ห้องเก็บอำพัน","cave",665,455,398,"box_wood",1560,105),
 ("geode_studio","สตูดิโอผ่าหินจีโอด","lab",643,1435,354,"table_low",330,103),
 ("underground_lake","ท่าแพทะเลสาบใต้ดิน","cave",654,535,358,"lantern_paper",1490,128),
 ("sandstone_steps","บันไดสลักหน้าผา","mesa",669,1440,444,"cactus_succulent",285,113),
 ("seed_bunker","คลังเมล็ดใต้เนินดิน","garden",651,520,395,"rice_sack",1510,108),
 ("paper_marbling","โรงลอยสีบนกระดาษ","attic",651,1425,344,"bottle_liquor",335,93),
 ("letterpress_type","ห้องตู้ตัวอักษรเรียงมือ","attic",666,465,410,"school_desk",1470,107),
 ("puppet_screen","โรงฉายเงากระดาษ","hall",653,1350,420,"stool_plastic",345,99),
 ("glassblower","เตาเป่าแก้วกลวง","hangar",665,495,425,"woodpile",1520,135),
 ("weaving_pit","กี่ทอผ้าแบบหลุม","attic",650,1400,407,"basket_bamboo",335,106),
 ("bookbindery","ห้องเย็บสันหนังสือ","hall",663,490,360,"cabinet",1480,232),
 ("porcelain_clinic","ห้องซ่อมชามกระเบื้อง","lab",649,1435,367,"chair_wood",285,131),
 ("felt_workshop","โต๊ะขึ้นรูปหมวกสักหลาด","attic",663,487,351,"wardrobe_mirror",1510,245),
 ("lantern_launch","ลานประกอบโคมกระดาษ","garden",651,1405,400,"shack",288,205),
 ("indigo_vats","ลานหมักคราม","garden",674,470,349,"clothesline",1520,211),
 ("zoetrope","หอภาพเคลื่อนไหว","hall",648,1410,410,"bench_bamboo",325,99),
 ("long_camera","ห้องกล้องรูเข็ม","attic",662,495,364,"curtain",1500,225),
 ("phonograph","ห้องอัดเสียงกระบอกไข","hall",655,1425,398,"cabinet",315,211),
 ("planetarium","โดมฉายหมู่ดาว","lab",649,520,405,"school_desk",1500,107),
 ("mirror_maze","ทางแยกในเขาวงกตกระจก","hall",657,1410,437,"flower_pot",310,102),
 ("music_box","เวทีในกล่องดนตรี","micro",674,478,422,"old_photo",1510,103),
 ("clock_escapement","ทางเดินในนาฬิกาลูกตุ้ม","micro",655,1395,434,"chain_hanging",365,199),
 ("typewriter_keys","เมืองใต้แป้นพิมพ์ดีด","micro",650,489,351,"letter",1510,97),
 ("prism_fountain","ลานน้ำพุแยกลำแสง","roof",663,1430,420,"bench_bamboo",330,99),
 ("orrery","ระเบียงแบบจำลองสุริยะ","roof",656,497,402,"school_desk",1515,115),
 ("noodle_dryer","ตรอกตากเส้นหมี่","garden",650,1405,398,"noodle_cart",295,186),
 ("sugar_house","โรงเคี่ยวน้ำตาลโตนด","wetland",668,495,382,"tree_sugar_palm",1530,382),
 ("rice_mortar","ลานกระเดื่องตำข้าว","garden",649,1445,360,"haystack",295,176),
 ("cheese_cave","ถ้ำบ่มเนยแข็ง","cave",667,490,382,"bucket",1510,90),
 ("steam_laundry","ลานซักผ้าพลังไอน้ำ","dock",647,1395,389,"clothesline",293,200),
 ("parcel_chute","โถงคัดพัสดุด้วยรางลื่น","hangar",658,510,422,"cardboard_box",1510,111),
 ("cinema_queue","ลานโรงหนังกลางแปลง","roof",654,1415,425,"chair_wood",330,129),
 ("night_tram","วงเวียนรถราง","roof",672,506,384,"street_lamp",1490,270),
 ("rain_harvest","ลานเก็บน้ำฝน","wetland",651,1395,397,"water_jar",330,155),
 ("sundial_court","ลานนาฬิกาเงาต้นไม้","mesa",658,485,382,"sign_wood",1520,135),
)

def ring(p,x,y,r,n,col,hub=0):
    p.circ(x,y,r,None,col)
    for k in range(n):
        a=TAU*k/n;p.line([(x,y),(x+r*math.cos(a),y+r*math.sin(a))],col,max(2,r*.051))
    if hub:p.circ(x,y,hub,GOLD)

def timber(p,a,b):
    stage.brace(p,a,b,12,WOOD)

def bench(p,x,y,w,h):
    stage.trestle(p,x+9,y,w-35,h-7,WOOD)
    stage.block(p,x-7,y-h+7,w+3,9,27,mix(WOOD,PAPER,.37))

def slats(p,x,y,w,h,n,col):
    stage.block(p,x,y+h,w,h,7,col)
    for j in range(1,n):
        xx=x+j*w/n
        p.line([(xx,y+2),(xx-2,y+h-2)],shade(col,.65),2)
        p.line([(xx+3,y+3),(xx+2,y+h-3)],mix(col,PAPER,.39),1.4)
    for xx in (x+6,x+w-6):
        for yy in (y+5,y+h-5):p.circ(xx,yy,1.9,INK,False)

def amphora(p,x,y,r,col):
    p.curve([(x-.65*r,y),(x-r,y-.68*r),(x-.72*r,y-1.42*r),(x-.37*r,y-1.65*r),
             (x-.40*r,y-1.89*r),(x+.40*r,y-1.89*r),(x+.37*r,y-1.65*r),(x+.72*r,y-1.42*r),
             (x+r,y-.68*r),(x+.65*r,y)],col)
    p.ell(x,y-1.89*r,.41*r,.11*r,INK)
    for u in (.55,.70):
        p.line([(x-.89*r,y-r*u),(x-.04*r,y-r*(u-.12)),(x+.89*r,y-r*u)],
               mix(col,PAPER,.45),r*.043,smooth_=True)

def glass(p,x,y,rx,ry):
    p.ell(x,y,rx,ry,mix(GLASS,TEAL,.32),shade=.95)
    p.line([(x-rx*.59,y),(x-rx*.43,y-ry*.55),(x-rx*.21,y-ry*.73)],PAPER,3,smooth_=True)
    p.line([(x+rx*.2,y+ry*.8),(x+rx*.62,y+ry*.6),(x+rx*.8,y+ry*.25)],TEAL,2.7,smooth_=True)

def aviation(p,key):
    if key=="balloon_post":
        p.ell(-20,-252,123,136,ROSE)
        p.curve([(-20,-386),(-50,-344),(-62,-264),(-53,-188),(-29,-128),
                 (-83,-161),(-120,-235),(-107,-319),(-69,-367)],mix(ROSE,CLAY,.68),False)
        for n in (-2,-1,0,1,2):
            p.line([(-20,-385),(-20+n*39,-299),(-20+n*46,-224),(-20+n*16,-136)],PAPER,3,smooth_=True)
        for x in (-68,28):p.line([(x,-139),(x*.72,-75)],WOOD,4)
        slats(p,-64,-80,93,61,8,WOOD);p.rect(-52,-65,28,21,PAPER)
        for x in (100,190):timber(p,(x,0),(x,-94))
        p.line([(29,-62),(97,-45),(188,-89)],WOOD,3,smooth_=True)
    elif key=="kite_port":
        p.poly([(-205,-205),(-11,-377),(168,-238),(34,-70)],PAPER)
        p.poly([(-205,-205),(-11,-377),(0,-217)],TEAL)
        p.poly([(0,-217),(168,-238),(34,-70)],CLAY)
        p.line([(-205,-205),(168,-238)],WOOD,4);p.line([(-11,-377),(34,-70)],WOOD,4)
        p.line([(34,-70),(119,-46),(87,-21),(177,-8)],WOOD,3,smooth_=True)
        for x,y in ((62,-56),(113,-37),(110,-17)):p.poly([(x-10,y-7),(x+10,y+7),(x+11,y-7),(x-10,y+7)],GOLD)
    elif key=="parachute_loft":
        for x in (-207,200):timber(p,(x,0),(x,-351))
        timber(p,(-215,-344),(214,-344))
        for n in range(8):
            x=-167+n*42;p.curve([(x,-333),(x+45,-333),(x+52,-190),(x+20,-142-17*(n%3)),(x-12,-200)],(PAPER,TEAL,CLAY)[n%3])
            p.line([(x+20,-144-17*(n%3)),(23,-42)],IRON,2)
        p.rect(-10,-48,66,36,WOOD,r=7)
    elif key=="cloud_ferry":
        p.curve([(-240,-162),(-182,-58),(-31,-22),(144,-44),(246,-159),(72,-108),(-102,-112)],WOOD)
        timber(p,(-24,-90),(-24,-339))
        p.curve([(-18,-333),(143,-224),(167,-145),(-15,-121)],PAPER)
        for x in (-133,66):p.line([(x,-103),(x+81,-20)],GOLD,9)
        for x in (-181,158):p.ell(x,-25,59,12,GLASS)
    elif key=="pigeon_loft":
        for x in (-119,116):timber(p,(x,0),(x,-140))
        slats(p,-162,-287,312,158,12,WOOD);p.poly([(-187,-281),(-13,-375),(176,-280)],CLAY)
        for j in range(3):
            y=-356+j*24;half=(y+375)*1.78
            p.line([(-13-half,y),(-13+half,y)],shade(CLAY,.76),3)
            for dx in range(-int(half)+13,int(half)-13,27):
                p.line([(-13+dx,y),(-20+dx,y+9)],shade(CLAY,.75),2)
        stage.block(p,-188,-276,366,8,13,WOOD)
        for n in range(6):
            x=-117+n%3*96;y=-236+n//3*69;p.ell(x,y,25,30,INK);p.rect(x-31,y+23,61,6,PAPER)
        p.line([(130,-4),(63,-131)],WOOD,7)
        for n in range(6):p.line([(128-n*10,-10-n*18),(150-n*10,-10-n*18)],WOOD,4)
    elif key=="airship_dock":
        p.ell(-5,-233,225,96,PAPER)
        p.curve([(-217,-216),(-135,-190),(10,-178),(150,-191),(209,-219),
                 (174,-178),(97,-151),(-29,-141),(-145,-162)],mix(PAPER,WOOD,.40),False)
        for x in (-153,-72,8,88,157):
            h=95*math.sqrt(1-(x/225)**2);p.ell(x,-233,15,h,None,WOOD)
        p.poly([(154,-268),(233,-354),(237,-258),(215,-216)],TEAL)
        for x in (-93,67):p.line([(x,-146),(x*.7,-88)],INK,4)
        slats(p,-87,-91,152,46,9,WOOD);timber(p,(174,0),(174,-135))
        for xx in (-61,-24,13):p.ell(xx,-72,9,8,GLASS,IRON)
        p.poly([(120,-190),(181,-158),(231,-161),(179,-201)],shade(TEAL,.81))
    elif key=="wind_tunnel":
        for x in (-171,117):p.poly([(x-26,0),(x+38,0),(x+16,-95),(x-6,-95)],IRON)
        p.poly([(-205,-240),(107,-304),(198,-248),(176,-109),(-177,-77)],GLASS)
        p.ell(-184,-158,51,82,IRON);ring(p,-185,-158,38,7,PAPER,7)
        for n in range(5):p.line([(-119,-203+n*23),(-23,-218+n*23),(68,-204+n*20),(146,-225+n*19)],PAPER,3,smooth_=True)
    elif key=="cable_gondola":
        p.line([(-254,-283),(258,-385)],INK,8)
        for x in (-40,38):ring(p,x,-337-x*.21,14,6,IRON,3)
        p.line([(-48,-329),(1,-241),(48,-348)],IRON,9)
        p.rect(-135,-247,274,175,TEAL,r=28)
        for x in (-109,-28,53):p.rect(x,-221,64,78,GLASS,r=8)
        p.line([(-120,-97),(122,-97)],PAPER,7)
        for x in (-199,176):p.rect(x,-61,18,61,WOOD)
    elif key=="roof_apiary":
        for n in range(3):
            x=-185+n*132; h=151+n%2*54
            for dx in (0,79):p.rect(x+dx,-42,10,42,WOOD)
            for yy in range(-h,-42,31):p.rect(x-7,yy,107,30,(PAPER,GOLD,TEAL)[n])
            p.poly([(x-20,-h),(x+44,-h-36),(x+112,-h)],WOOD)
            for yy in range(-h+13,-45,31):
                p.line([(x+20,yy),(x+52,yy)],shade(WOOD,.61),3)
            stage.block(p,x+10,-51,65,5,11,WOOD)
            p.rect(x+24,-66,40,9,INK)
            for j in range(4):p.ell(x+j*13,-h-55-j%2*17,4,2,GOLD)
    else: # solar kitchen
        for d in (-1,1):timber(p,(d*123,0),(d*33,-136))
        p.curve([(-205,-291),(-121,-142),(5,-112),(157,-177),(213,-255),(22,-202)],GLASS)
        for x in range(-148,173,46):p.line([(x,-212+(x+26)**2/1100),(x*.65,-148)],PAPER,4)
        p.line([(-25,-166),(17,-289)],IRON,9)
        p.curve([(-44,-317),(72,-317),(55,-265),(-29,-265)],INK);p.ell(14,-316,59,13,WOOD)

def waterways(p,key):
    if key=="kelp_farm":
        for n in range(13):
            x=-211+n*34;h=166+139*(.5+.5*math.sin(n*2.35))
            p.taper([(x,0),(x-18,-h*.35),(x+18,-h*.64),(x+2,-h)],17,3,MOSS)
            for j in range(3):
                y=-h*(.22+j*.21);d=(-1)**(n+j)
                p.curve([(x,y),(x+d*37,y-17),(x+d*49,y-54),(x+d*19,y-40)],TEAL)
        p.line([(-240,-51),(-56,-27),(227,-63)],WOOD,5,smooth_=True)
    elif key=="bathysphere":
        p.line([(0,-400),(0,-279)],IRON,10);p.circ(0,-153,131,IRON)
        p.rect(-41,-309,82,31,GOLD);p.ell(0,-310,45,11,INK)
        for x,r in ((-68,24),(12,44),(87,19)):
            p.circ(x,-149,r+8,GOLD);glass(p,x,-149,r,r)
        for n in range(16):
            a=n*TAU/16;p.circ(120*math.cos(a),-153+120*math.sin(a),4,PAPER)
        for d in (-1,1):p.line([(d*64,-47),(d*96,-11),(d*148,-11)],IRON,12)
    elif key=="jelly_gallery":
        for n in range(3):
            x=-145+n*144;y=-205-n%2*50;glass(p,x,-170,69,156)
            p.curve([(x-40,y),(x-33,y-28),(x,y-45),(x+31,y-32),(x+40,y)],(ROSE,TEAL,GOLD)[n])
            for j in range(5):
                dx=(j-2)*14
                p.line([(x+dx,y),(x+dx+7,y+24),(x+dx-10,y+62),(x+dx+6,y+93-7*(j%3))],PAPER,3,smooth_=True)
            p.rect(x-63,-27,126,26,IRON)
    elif key=="whale_fall":
        p.line([(-237,-47),(-140,-77),(0,-113),(140,-97),(229,-154)],PAPER,15,smooth_=True)
        for n in range(10):
            x=-178+34*n;h=84+75*math.sin(n*math.pi/10)
            p.line([(x,-72-n*2),(x-27,-h-50),(x-13,-h-89),(x+17,-h-103)],PAPER,10-n*.5,smooth_=True)
        p.poly([(108,-92),(160,-166),(231,-190),(208,-137),(175,-121),(221,-128),(190,-103)],PAPER)
        p.ell(169,-146,11,7,INK)
    elif key=="tide_calendar":
        for n in range(8):
            x=-196+n*53;h=133+24*n
            p.poly([(x-13,0),(x-10,-h),(x+10,-h-7),(x+15,0)],IRON)
            for j in range(2+n//2):p.line([(x-8,-h+23+j*18),(x+7,-h+19+j*18)],PAPER,3)
        p.line([(-202,-80),(-80,-100),(77,-82),(198,-113)],TEAL,7,smooth_=True)
    elif key=="pearl_barges":
        for n in range(3):
            x=-203+n*132;y=-9-n%2*35
            p.curve([(x-25,y-80),(x+9,y-12),(x+99,y),(x+141,y-79)],WOOD)
            p.ell(x+54,y-76,77,17,TEAL)
            p.line([(x-10,y-57),(x+37,y-37),(x+96,y-34),(x+123,y-52)],mix(WOOD,PAPER,.49),3,smooth_=True)
            for j in range(5):p.circ(x+11+j*19,y-85-7*(j%2),8,PAPER)
        timber(p,(-148,-94),(-148,-316));p.poly([(-165,-306),(89,-272),(150,-213),(-184,-257)],PAPER)
    elif key=="wave_organ":
        for n in range(9):
            x=-184+n*45;h=95+213*abs(math.sin(n*.43+.21))
            p.rect(x-15,-h,31,h-18,IRON);p.ell(x,-h,16,8,GOLD);p.ell(x,-h,10,4,INK)
            p.rect(x-17,-61,35,12,GOLD)
        p.poly([(-223,0),(-198,-36),(191,-36),(224,0)],CLAY)
    elif key=="mangrove_walk":
        for n,x in enumerate((-181,-52,151)):
            for j in range(7):
                dx=(j-3)*20;p.line([(x,-144),(x+dx*.61,-86),(x+dx,0)],WOOD,6,smooth_=True)
            timber(p,(x,-114),(x-5,-233))
            for j,(dx,dy,w,h) in enumerate(((-30,-6,57,38),(33,-16,60,43),(-4,-41,50,37),(-6,1,62,32))):
                p.ell(x+dx,-245+dy,w,h,shade(MOSS,.84+j*.06),False,shade=.86)
        p.line([(-240,-90),(-91,-114),(45,-112),(212,-151)],WOOD,18)
        for x in (-212,-53,113,193):timber(p,(x,-56),(x,-176-x*.12))
    elif key=="coracle_yard":
        for n in range(3):
            x=-154+n*133;y=-75-n%2*97
            p.ell(x,y,77,64,WOOD)
            for j in range(-2,3):
                p.ell(x,y,16+abs(j)*23,52,None,GOLD)
                p.line([(x-64,y+j*17),(x+65,y+j*17)],GOLD,3)
        for x in (-170,134):timber(p,(x,0),(x,-111))
        p.line([(-189,-25),(136,-237)],WOOD,9)
    else:
        for x in (-163,155):timber(p,(x,0),(x,-178))
        slats(p,-183,-242,356,135,13,TEAL)
        p.poly([(-212,-240),(5,-351),(205,-236)],WOOD)
        for n in range(6):
            x=-143+n*50;p.rect(x,-204,38,45,PAPER);p.line([(x+4,-194),(x+19,-182),(x+34,-193)],WOOD,2)
        p.line([(-119,-109),(-199,-5)],WOOD,6)
        for n in range(5):p.line([(-121-n*14,-98+n*18),(-95-n*14,-98+n*18)],WOOD,4)

def underground(p,key):
    if key=="salt_cathedral":
        for n in range(10):
            x=-208+45*n;h=156+148*math.sin(n*1.67)**2
            p.poly([(x-26,0),(x-25,-h+31),(x-3,-h-19),(x+25,-h+7),(x+32,0)],GLASS)
            p.poly([(x-3,-h-19),(x+25,-h+7),(x+32,0),(x+5,-7)],PAPER)
            p.poly([(x-26,0),(x-25,-h+31),(x-3,-h-19),(x-12,-h+44),(x-11,-9)],TEAL,False,a=.53)
            p.line([(x-3,-h-17),(x+4,-h*.46),(x+5,-12)],PAPER,2)
            for j in range(4):p.line([(x-17,-h+70+j*18),(x-2,-h+59+j*18)],TEAL,2)
        for x,h in ((-201,58),(-169,43),(-38,49),(67,32),(179,66)):
            p.poly([(x-18,-1),(x-31,-h+11),(x-19,-h),(x+11,-16),(x+15,-1)],GLASS)
            p.poly([(x-19,-h),(x+11,-16),(x+15,-1),(x+4,-6)],PAPER,False)
    elif key=="root_library":
        p.curve([(-223,0),(-166,-126),(-148,-293),(-63,-356),(90,-340),(166,-245),(212,0),(143,-29),
                 (116,-194),(57,-236),(-61,-230),(-100,-127),(-96,-12)],WOOD)
        for n in range(3):
            y=-34-64*n
            for j in range(7):
                x=-87+j*25;ht=39+(j*11+n*7)%21
                p.rect(x,y-ht,19,ht,(CLAY,TEAL,GOLD,PLUM)[(n+j)%4]);p.line([(x+3,y-9),(x+15,y-9)],PAPER,2)
            p.rect(-103,y,206,11,WOOD)
        for x in (-142,-100,101):p.line([(x,0),(x*.8,-116),(x*.9,-187)],shade(WOOD,.6),5,smooth_=True)
    elif key=="lava_tube":
        p.curve([(-243,0),(-204,-199),(-100,-308),(72,-346),(196,-209),(235,0),
                 (140,-15),(120,-156),(56,-237),(-47,-232),(-109,-143),(-124,0)],IRON)
        for j in range(6):
            x=-195+j*69;y=-155-130*math.sin(j*.55)
            p.line([(x-18,y+28),(x+6,y),(x-2,y-25),(x+19,y-40)],CLAY,5)
        for n in range(6):p.ell(-80+n*34,-14+6*(n%2),18,6,WOOD)
    elif key=="listening_well":
        p.rect(-130,-76,260,76,CLAY);p.ell(0,-76,129,36,PAPER);p.ell(0,-79,101,25,INK)
        p.line([(-85,-85),(-111,-199),(-70,-244),(0,-246)],GOLD,16,smooth_=True)
        p.poly([(-12,-261),(108,-332),(137,-236),(-7,-232)],GOLD)
        p.ell(118,-284,24,51,INK);p.line([(31,-244),(50,-120),(83,-89)],IRON,7)
    elif key=="mushroom_press":
        bench(p,-167,0,319,87)
        for x,h in ((-100,208),(81,285),(8,172)):
            p.curve([(x-18,-94),(x-12,-h+27),(x+11,-h+26),(x+22,-93)],PAPER)
            p.curve([(x-72,-h),(x-45,-h-46),(x+7,-h-60),(x+60,-h-34),(x+74,-h),(x,-h+12)],CLAY)
            for n in range(5):p.line([(x-55+n*26,-h+3),(x,-h+15)],PAPER,3)
        for n in range(14):p.circ(-108+n*17,-104-8*(n%3),2+n%3,PLUM)
    elif key=="amber_vault":
        for n,(x,y,r) in enumerate(((-128,-96,84),(24,-176,123),(163,-61,56))):
            p.poly([(x-r,y),(x-r*.5,y-r),(x+r*.4,y-r*.87),(x+r,y-r*.25),
                    (x+r*.72,y+r*.73),(x-r*.45,y+r*.90)],GOLD)
            p.poly([(x-r*.50,y-r),(x-r*.30,y+.1*r),(x-r*.45,y+r*.90),(x-r,y)],CLAY)
            p.ell(x+4,y,r*.16,r*.09,WOOD)
            for d in (-1,1):p.ell(x-1,y+d*r*.14,r*.24,r*.078,PAPER)
    elif key=="geode_studio":
        bench(p,-202,0,392,86)
        for x,rx in ((-85,111),(122,67)):
            for sc,col in ((1,IRON),(.84,PAPER),(.70,PLUM),(.48,INK)):
                p.poly([(x+rx*sc*math.cos(n*TAU/9),-191+rx*sc*(1+.11*math.sin(n*3))*math.sin(n*TAU/9)) for n in range(9)],col)
            for n in range(8):
                a=n*TAU/8;p.poly([(x+rx*.62*math.cos(a-.11),-191+rx*.62*math.sin(a-.11)),(x+rx*.36*math.cos(a),-191+rx*.36*math.sin(a)),(x+rx*.62*math.cos(a+.11),-191+rx*.62*math.sin(a+.11))],GLASS)
    elif key=="underground_lake":
        p.ell(0,-46,232,44,TEAL)
        for n in range(8):
            x=-144+n*37;p.line([(x-19,-41),(x+58,-88)],WOOD,17)
        for d in (-1,1):p.line([(d*87,-53),(d*60,-182),(0,-198)],WOOD,8)
        p.line([(0,-195),(0,-125)],INK,3);p.rect(-15,-126,30,44,GOLD,r=6)
        for n in range(5):p.line([(-185+n*75,-28),(-152+n*75,-31)],GLASS,3)
    elif key=="sandstone_steps":
        for n in range(7):
            x=-217+n*53;y=-n*43;w=394-n*49
            p.poly([(x,y),(x,y-40),(x+w,y-40),(x+w+32,y-53),(x+w+26,y),(x+12,y+7)],CLAY)
            p.line([(x,y-40),(x+w,y-40),(x+w+32,y-53)],PAPER,4)
        for x,y in ((-201,-33),(-38,-156),(119,-287)):p.line([(x,y),(x+12,y-88)],WOOD,6)
        p.line([(-190,-119),(-26,-243),(130,-374)],WOOD,3,smooth_=True)
    else:
        p.curve([(-235,0),(-193,-103),(-179,-229),(-67,-301),(79,-282),(150,-172),(223,-12)],MOSS)
        p.ell(0,-113,108,115,IRON);p.ell(0,-112,82,90,TEAL);ring(p,18,-116,34,6,GOLD,9)
        for n in range(8):
            a=n*TAU/8;p.circ(98*math.cos(a),-113+102*math.sin(a),5,PAPER)
        p.rect(124,-92,59,46,PAPER);p.ell(154,-68,12,16,MOSS)

def handcraft(p,key):
    if key=="paper_marbling":
        bench(p,-190,0,370,108)
        p.poly([(-176,-117),(-105,-214),(191,-219),(116,-119)],TEAL)
        for n in range(11):
            x=-142+n*25
            p.line([(x,-124),(x+46,-146),(x+12,-158),(x+64,-201)],(PAPER,CLAY,GOLD)[n%3],4,smooth_=True)
        p.line([(-184,-266),(-9,-251),(191,-271)],WOOD,4)
        for x in (-139,19,111):p.poly([(x,-261),(x+60,-259),(x+54,-204),(x-4,-205)],PAPER)
    elif key=="letterpress_type":
        for n in range(4):
            y=-21-n*73;slats(p,-194,y-64,373,63,9,WOOD)
            for j in range(8):
                x=-182+j*44;stage.block(p,x,y-17,30,39,5,INK)
                cuts=(((6,0),(14,-21),(24,0)),((8,-21),(8,-1),(23,-1)),
                      ((7,-20),(24,-20),(15,-2)),((8,-3),(8,-21),(23,-21),(22,-12),(9,-11)))
                p.line([(x+dx,y-25+dy) for dx,dy in cuts[(j+n)%4]],PAPER,3)
            p.rect(-8,y-10,46,6,GOLD)
    elif key=="puppet_screen":
        for x in (-211,207):timber(p,(x,0),(x,-340))
        p.rect(-199,-327,397,215,PAPER)
        p.curve([(-182,-311),(-113,-312),(-128,-228),(-171,-166),(-184,-121)],PLUM)
        p.curve([(182,-311),(117,-313),(128,-230),(166,-174),(184,-122)],PLUM)
        for x,sc in ((-63,1),(56,.78)):
            p.circ(x,-232,20*sc,INK);p.poly([(x-9,-212),(x+11,-214),(x+38*sc,-153),(x-18,-159)],INK)
            p.line([(x,-203),(x+33,-190),(x+52,-213)],INK,7)
            p.line([(x,-153),(x-9,-113)],WOOD,3)
        p.rect(-215,-114,431,49,CLAY)
    elif key=="glassblower":
        p.curve([(-201,-4),(-187,-149),(-99,-241),(50,-247),(153,-167),(172,-6)],CLAY)
        for xx,yy,ww in ((-134,-174,33),(-165,-141,42),(-173,-109,46),(83,-140,51),
                          (76,-96,65),(53,-66,72),(-149,-69,44),(-110,-199,45)):
            p.line([(xx,yy),(xx+ww,yy-3),(xx+ww+3,yy-15)],shade(CLAY,.72),2.6)
        for j in range(11):
            a0=math.pi*j/11;a1=math.pi*(j+1)/11-.022
            p.poly([(-20+rx*math.cos(a),-120-ry*math.sin(a))
                    for rx,ry,a in ((93,75,a0),(112,93,a0),(112,93,a1),(93,75,a1))],
                   mix(CLAY,PAPER,.17+.18*(j%3)),shade(CLAY,.76))
        p.ell(-20,-123,91,72,INK);p.ell(-15,-123,65,48,GOLD)
        for j in range(9):
            xx=-62+j*11;yy=-108+5*math.sin(j)
            p.ell(xx,yy,8,4,CLAY,False)
            p.line([(xx-5,yy),(xx,yy-2),(xx+3,yy-1)],PAPER,2)
        p.rect(47,-337,53,117,WOOD);p.rect(38,-345,71,16,IRON)
        p.line([(-10,-121),(189,-204)],IRON,7);glass(p,169,-197,28,21)
        for n in range(5):p.line([(-163+n*63,-44),(-122+n*63,-46)],PAPER,3)
    elif key=="weaving_pit":
        p.ell(0,-16,199,27,INK)
        for x in (-174,174):timber(p,(x,-3),(x,-324))
        timber(p,(-187,-316),(188,-316));timber(p,(-185,-132),(188,-132))
        for n in range(31):
            x=-143+n*9;p.line([(x,-305),(x+9,-124),(x-2,-38)],(PAPER,ROSE,GOLD)[n%3],3)
        for n in range(12):p.line([(-142,-122+n*7),(134,-119+n*7)],TEAL if n%4 else PLUM,4)
    elif key=="bookbindery":
        bench(p,-195,0,380,110)
        for x in (-125,121):timber(p,(x,-119),(x,-306))
        timber(p,(-142,-300),(142,-300))
        for n in range(5):
            x=-83+n*38;p.line([(x,-294),(x,-155)],PAPER,3)
        for n in range(7):p.rect(-104,-130-n*6,211,5,CLAY if n%4==0 else PAPER)
        p.line([(-110,-158),(-135,-209),(-63,-243),(9,-196),(98,-168)],GOLD,3,smooth_=True)
    elif key=="porcelain_clinic":
        bench(p,-196,0,377,119)
        p.curve([(-140,-232),(119,-232),(74,-142),(-3,-119),(-87,-146)],GLASS)
        p.ell(-10,-234,132,20,PAPER)
        p.line([(-79,-222),(-66,-191),(-76,-172),(-33,-150),(-13,-127)],GOLD,6)
        p.line([(-68,-190),(-26,-202),(-6,-219)],GOLD,5)
        p.poly([(111,-125),(133,-175),(162,-161),(163,-136)],PAPER)
    elif key=="felt_workshop":
        bench(p,-207,0,405,119)
        for n,x in enumerate((-135,-3,132)):
            p.rect(x-13,-209,25,80,WOOD)
            p.ell(x,-215,60,14,(PLUM,GOLD,TEAL)[n])
            p.curve([(x-40,-216),(x-31,-260-13*n),(x+18,-269-19*n),(x+43,-218)],(PLUM,GOLD,TEAL)[n])
            p.line([(x-36,-230),(x+38,-234)],INK,5)
    elif key=="lantern_launch":
        for x in (-188,176):timber(p,(x,0),(x,-338))
        p.line([(-191,-326),(0,-294),(189,-337)],WOOD,5,smooth_=True)
        for n,x in enumerate((-113,2,111)):
            y=-203+n%2*34;rx=39+4*n
            p.ell(x,y,rx,61,(CLAY,GOLD,TEAL)[n])
            for d in (-1,0,1):p.ell(x,y,rx*(.13+.56*abs(d)),58,None,PAPER)
            p.line([(x,y-62),(x,-309)],INK,3);p.rect(x-14,y+55,28,9,WOOD)
            p.line([(x,y+62),(x+3,y+82)],GOLD,4)
    else:
        for n,x in enumerate((-144,0,150)):
            amphora(p,x,-6,57+n%2*15,CLAY);p.ell(x,-6-1.89*(57+n%2*15),21,5,PLUM)
        for x in (-192,197):timber(p,(x,0),(x,-313))
        p.line([(-194,-303),(-21,-284),(200,-300)],WOOD,4,smooth_=True)
        for n in range(4):
            x=-154+n*82;p.poly([(x,-296),(x+60,-290),(x+64,-168+n%2*20),(x+2,-158+n%2*15)],(TEAL,PLUM)[n%2])

def illusions(p,key):
    if key=="zoetrope":
        p.ell(0,-14,105,19,WOOD);p.rect(-23,-133,46,116,GOLD)
        p.rect(-172,-262,344,128,PLUM);p.ell(0,-135,172,26,PLUM);p.ell(0,-262,172,31,INK)
        for n in range(10):
            x=-148+n*33;p.rect(x,-259,9,47,INK)
            p.ell(x+5,-186,11,8,PAPER);p.line([(x+5,-180),(x+13,-169),(x+20,-173-n%3*3)],PAPER,3)
    elif key=="long_camera":
        for x in (-137,-14,120):timber(p,(x,0),(0,-174))
        p.poly([(-155,-273),(-63,-291),(129,-255),(133,-175),(-65,-153),(-155,-173)],WOOD)
        for n in range(11):
            x=-64+n*16;p.line([(x,-276+n*2),(x+7,-222),(x,-163-n*.8)],INK,5)
        p.ell(141,-215,20,45,IRON);glass(p,151,-218,12,30)
        p.curve([(-157,-279),(-105,-299),(-70,-277),(-94,-197),(-147,-146),(-177,-171)],PLUM)
    elif key=="phonograph":
        bench(p,-180,0,343,94);p.rect(-154,-163,275,60,WOOD)
        p.rect(-93,-216,163,45,GOLD)
        for n in range(15):p.line([(-85+n*10,-211),(-85+n*10,-176)],WOOD,2)
        p.line([(54,-183),(77,-211),(41,-264),(7,-269)],IRON,10,smooth_=True)
        p.poly([(1,-257),(-127,-239),(-179,-348),(-102,-360),(10,-279)],GOLD)
        p.ell(-149,-303,32,63,WOOD);p.line([(120,-141),(152,-142),(153,-114),(171,-113)],IRON,6)
    elif key=="planetarium":
        for x in (-121,116):timber(p,(x,0),(0,-141))
        p.circ(-11,-167,62,IRON)
        for n in range(9):
            a=n*TAU/9;x=-11+89*math.cos(a);y=-167+89*math.sin(a)
            p.line([(-11,-167),(x,y)],GOLD,12);p.circ(x,y,15,GLASS)
        for n in range(22):
            x=-218+(n*97)%437;y=-252-(n*37)%109;p.circ(x,y,2+n%3,PAPER,False)
        p.line([(-158,-320),(-119,-294),(-70,-326),(-57,-351)],GLASS,2)
    elif key=="mirror_maze":
        for n in range(5):
            x=-212+n*88;y=-6-n%3*18;h=212+n%3*47;dx=(-1)**n*25
            p.poly([(x,y),(x+61,y-5),(x+68+dx,y-h),(x+dx,y-h+6)],IRON)
            p.poly([(x+6,y-9),(x+54,y-13),(x+60+dx,y-h+8),(x+7+dx,y-h+13)],GLASS)
            p.line([(x+11,y-49),(x+46+dx,y-h+31)],PAPER,4)
    elif key=="music_box":
        p.poly([(-201,-82),(-135,-137),(204,-137),(147,-81)],PAPER)
        p.rect(-201,-81,347,74,CLAY);p.poly([(146,-81),(204,-137),(204,-63),(146,-7)],WOOD)
        p.poly([(-137,-140),(-126,-305),(202,-325),(200,-144)],PLUM)
        p.ell(26,-226,99,68,GLASS);p.ell(-24,-112,54,10,GOLD)
        p.line([(-25,-118),(-11,-165),(-26,-208)],PAPER,7);p.circ(-27,-218,12,PAPER)
        p.poly([(-14,-188),(15,-154),(-51,-157)],ROSE);p.line([(-21,-194),(-47,-208),(-54,-227)],PAPER,5)
    elif key=="clock_escapement":
        for x,y,r,n in ((-98,-215,80,10),(47,-138,67,9),(134,-241,48,7)):
            p.ell(x+3,y+3,r,r,None,WOOD)
            p.ell(x,y,r-7,r-7,None,GOLD)
            ring(p,x,y,r,n,GOLD,14)
            for j in range(n*2):
                a=j*TAU/(2*n);p.line([(x+r*math.cos(a),y+r*math.sin(a)),(x+(r+8)*math.cos(a),y+(r+8)*math.sin(a))],WOOD,8)
        p.line([(51,-331),(24,-285),(-97,-235)],IRON,11)
        p.line([(52,-328),(109,-53)],WOOD,7);p.ell(109,-44,38,25,GOLD)
    elif key=="typewriter_keys":
        for row in range(3):
            for n in range(5):
                x=-180+n*83+row*9;y=-234+row*92
                p.line([(x,y+8),(x+30,y+77)],IRON,11)
                p.ell(x,y,35,18,INK);p.ell(x,y-4,29,13,PAPER)
                p.line([(x-8,y),(x-2,y-9),(x+8,y)],INK,3)
        p.line([(-177,-8),(194,-8)],WOOD,15)
    elif key=="prism_fountain":
        p.ell(0,-25,192,32,IRON);p.ell(0,-32,167,20,TEAL)
        for n in range(5):
            x=(n-2)*44;h=161-abs(n-2)*23
            pts=[(x+u*52,-34-h*4*u*(1-u)) for u in (j/18 for j in range(19))]
            p.line(pts,GLASS,5)
        p.poly([(-91,-57),(-6,-255),(39,-271),(101,-73),(40,-63)],GLASS)
        p.poly([(-6,-255),(39,-271),(101,-73),(60,-82)],TEAL)
        for n,col in enumerate((CLAY,GOLD,MOSS,TEAL,PLUM)):p.line([(38,-143),(203,-202+n*19)],col,5)
    else:
        p.ell(0,-11,126,17,WOOD);p.rect(-18,-171,36,151,GOLD)
        for n,r in enumerate((56,99,146,194)):
            p.ell(0,-184,r,r*.32,None,IRON)
            a=.68+n*1.77;x=r*math.cos(a);y=-184+r*.32*math.sin(a)
            p.line([(0,-184),(x,y)],WOOD,4);p.circ(x,y,9+4*n,(TEAL,CLAY,PLUM,GLASS)[n])
        p.circ(0,-184,31,GOLD);p.ell(0,-184,50,12,None,PAPER)

def daily_life(p,key):
    if key=="noodle_dryer":
        for x in (-185,181):timber(p,(x,0),(x,-315))
        for n in range(2):
            y=-286+n*129;timber(p,(-204,y),(198,y-8))
            for j in range(28):
                x=-159+j*12;p.line([(x,y-3),(x+1,y+75+j%4*4),(x+5,y+86+j%4*4),(x+8,y+12)],PAPER,2,smooth_=True)
    elif key=="sugar_house":
        p.rect(-165,-97,287,92,CLAY)
        p.curve([(-184,-183),(146,-183),(101,-108),(-39,-88),(-143,-123)],IRON)
        p.ell(-19,-185,165,27,GOLD);p.line([(-30,-181),(158,-312)],WOOD,10)
        p.ell(-18,-48,48,24,INK)
        for n in range(3):p.line([(-90+n*53,-224),(-72+n*53,-253),(-98+n*53,-280)],PAPER,3,smooth_=True)
    elif key=="rice_mortar":
        p.curve([(-190,-106),(-53,-106),(-63,-27),(-111,-10),(-170,-28)],WOOD)
        p.ell(-120,-109,71,16,INK)
        p.poly([(-25,-7),(29,-138),(85,-6)],WOOD)
        p.line([(-128,-194),(211,-84)],WOOD,16);p.line([(-126,-192),(-124,-122)],WOOD,23)
        p.circ(40,-138,12,GOLD)
        for x in (132,157,181):p.line([(x,-107),(x+5,-118)],IRON,4)
    elif key=="cheese_cave":
        for x in (-191,183):timber(p,(x,0),(x,-336))
        for row in range(3):
            y=-28-row*103;timber(p,(-207,y),(204,y))
            for j in range(4):
                x=-138+j*91;p.rect(x-37,y-44,74,35,GOLD);p.ell(x,y-10,37,8,GOLD);p.ell(x,y-44,37,9,PAPER)
                for n in range(3):p.ell(x-19+n*17,y-30+n%2*6,4,3,WOOD)
    elif key=="steam_laundry":
        p.rect(-179,-208,215,198,TEAL,r=13);p.circ(-71,-104,66,IRON);glass(p,-71,-104,48,48)
        p.rect(-160,-197,134,25,PAPER)
        for n in range(3):p.circ(-144+29*n,-185,6,CLAY)
        p.line([(26,-165),(80,-167),(87,-274),(166,-274)],IRON,12)
        p.rect(94,-243,93,222,WOOD,r=7)
        for y in range(-223,-44,24):p.line([(105,y),(171,y-3)],PAPER,4)
    elif key=="parcel_chute":
        for x,h in ((-163,288),(10,154),(175,61)):timber(p,(x,0),(x,-h))
        pts=[(-219,-326),(-47,-270),(57,-246),(-42,-181),(-127,-158),(22,-98),(213,-74)]
        p.line(pts,INK,26);p.line(pts,WOOD,18)
        for x,y in ((-145,-307),(18,-260),(-76,-169),(144,-84)):
            p.rect(x-22,y-29,46,26,CLAY);p.rect(x-2,y-29,7,26,PAPER)
    elif key=="cinema_queue":
        for x in (-194,191):timber(p,(x,0),(x,-341))
        p.rect(-187,-326,373,209,INK);p.rect(-175,-314,349,185,PAPER)
        p.circ(-84,-232,21,GOLD)
        p.poly([(-175,-141),(-76,-226),(9,-166),(64,-206),(174,-148),(174,-130),(-175,-130)],TEAL)
        for n in range(4):
            x=-158+n*91;slats(p,x,-69,65,41,5,WOOD)
            for dx in (4,55):p.line([(x+dx,-29),(x+dx,-6)],IRON,5)
    elif key=="night_tram":
        for x in (-126,114):ring(p,x,-40,32,8,IRON,9)
        p.rect(-212,-233,420,177,CLAY,r=22)
        for n in range(6):p.rect(-186+n*62,-208,47,77,GLASS,r=4)
        p.rect(-217,-242,431,16,PAPER,r=5);p.line([(-70,-243),(16,-314),(79,-292),(27,-243)],IRON,5)
        p.line([(-197,-94),(192,-94)],GOLD,8);p.circ(-187,-115,11,PAPER)
    elif key=="rain_harvest":
        for x in (-154,133):p.rect(x-11,-144,23,144,IRON)
        p.poly([(-206,-321),(-47,-251),(167,-336),(197,-315),(-43,-210)],TEAL)
        for j in range(1,9):
            u=j/9
            p.line([(-47+214*u,-251-85*u),(-43+240*u,-210-105*u)],shade(TEAL,.67),2.3)
        p.line([(-47,-218),(-49,-172),(61,-171),(61,-127)],IRON,12)
        amphora(p,58,-4,69,CLAY)
        for n in range(8):p.line([(-160+n*42,-321),(-172+n*42,-296)],GLASS,3)
    else:
        p.ell(0,-37,205,44,CLAY);p.ell(0,-43,183,32,PAPER)
        for n in range(13):
            a=n*math.pi/12;p.line([(146*math.cos(a),-41+23*math.sin(a)),(177*math.cos(a),-41+31*math.sin(a))],WOOD,4)
        p.taper([(-15,-45),(-30,-137),(-10,-229),(21,-299)],36,8,WOOD)
        for x,y,dx in ((-27,-130,-96),(-14,-213,73),(0,-251,-54)):
            p.line([(x,y),(x+dx*.7,y-29),(x+dx,y-64)],WOOD,7)
        p.poly([(-19,-46),(136,-29),(43,-38)],shade(CLAY,.72),False)

PAINTERS=(aviation,waterways,underground,handcraft,illusions,daily_life)
BIOMES={
    "cloud":((117,148,160),(157,128,102)), "coast":((114,159,165),(191,169,123)),
    "hangar":((115,137,139),(133,123,108)), "roof":((128,145,151),(147,134,122)),
    "lab":((127,156,161),(157,161,153)), "mesa":((177,141,120),(192,161,119)),
    "sea":((50,108,130),(117,145,131)), "dock":((114,149,154),(148,116,88)),
    "wetland":((99,143,125),(142,133,98)), "cave":((83,90,110),(128,117,105)),
    "garden":((121,157,125),(153,149,109)), "micro":((153,133,116),(166,139,112)),
    "attic":((160,134,105),(142,109,84)), "hall":((147,139,146),(156,133,117)),
}

def horizon(c,m,kind,seed,base):
    from . import locations as loc
    p=Pen(c,m["k"],ol=2);wall,floor_col=BIOMES[kind];r=random.Random(seed)
    if kind in ("lab","hall","hangar","attic"):
        # Seal antialiased joins between the separately painted wall and floor.
        p.rect(loc.X0,base-13,loc.X1-loc.X0,26,floor_col,False)
        loc.room(c,m,wall,floor_col,base,{"lab":"tiles","attic":"planks"}.get(kind,"plaster"))
        if kind=="hangar":
            for x in range(-400,2800,500):
                p.line([(x,base-38),(x,108),(x+250,-39),(x+500,108)],IRON,16)
                p.line([(x,110),(x+500,110),(x+250,-35),(x+250,109)],IRON,8)
        elif kind=="lab":
            for x in range(-240,2630,590):
                p.rect(x,89,347,135,IRON,r=17);p.rect(x+10,99,327,115,GLASS,r=12)
                for dx in (45,67):p.line([(x+dx,201),(x+dx+95,107)],PAPER,3)
        elif kind=="attic":
            for x in range(-310,2700,610):
                p.line([(x,base-16),(x,144),(x+246,-61)],WOOD,22)
                p.line([(x+4,253),(x+134,106)],WOOD,12)
        else:
            for x in range(-210,2600,420):
                p.line([(x,base-60),(x,203),(x+89,121),(x+220,121),(x+301,201),(x+301,base-60)],mix(wall,PAPER,.48),12)
        return
    if kind in ("cave","sea","micro"):
        from .core import vgrad,lit
        vgrad(c,(loc.X0,loc.Y0,loc.X1,base+60),[(0,lit(shade(wall,.52),m["k"])),(1,lit(mix(wall,PAPER,.35),m["k"]))])
        if kind=="cave":
            stage.geology(p,kind,base,wall,seed)
        elif kind=="sea":
            for n in range(48):
                x=r.randint(-320,2720);y=r.randint(40,base-50);rad=r.randint(3,14)
                p.ell(x,y,rad,rad,None,GLASS,a=.50)
            loc.light_shafts(c,m,200,-140,2500,base+100,9,.09)
            stage.geology(p,kind,base,mix(wall,TEAL,.32),seed)
        else:
            for n in range(30):
                x=r.randint(-330,2720);y=r.randint(0,base-40);rr=r.randint(14,79)
                p.circ(x,y,rr,mix(wall,PAPER,.32),False,a=.28)
    else:
        loc.sky(c,m,base+45)
        if kind in ("garden","wetland"):
            loc.treeline(c,m,base-5,153,seed,n=18)
        elif kind in ("mesa","coast"):
            art.ridge(c,m,base-75,189,seed)
            if kind=="mesa":
                stage.strata(p,r,base+3,126,mix(wall,IRON,.35))
        elif kind=="roof":
            for x in range(-410,2800,97):
                ht=r.randint(70,213);p.rect(x,base-ht,102,ht,mix(wall,IRON,r.random()))
                for i in range(3):
                    for j in range(ht//41):p.rect(x+12+i*28,base-ht+14+j*36,12,18,GOLD if m["lights"] else GLASS,False)
        elif kind=="cloud":
            art.cloudbank(c,m,seed,base-117)
    loc.ground(c,m,base,floor_col,seed,speck=kind not in ("roof","dock","cloud"))
    if kind in ("dock","coast","wetland","cloud"):
        if kind!="cloud":
            p.poly([(-330,base-79),(2730,base-93),(2730,base+5),(1700,base-5),(910,base+16),(-330,base+4)],mix(wall,TEAL,.65),False)
            for n in range(84):
                x=r.randint(-320,2720);y=r.randint(base-54,base-1)
                p.line([(x,y),(x+r.randint(15,77),y-2)],mix(wall,PAPER,.52),2.1)
            art.waterlight(c,m,base-65,base+5,910,seed)
        if kind in ("dock","cloud"):
            for n in range(14):
                y=base+20+n*n*2;p.line([(-320,y),(2720,y+3)],shade(floor_col,.54),3)
            for x in range(-300,2800,155):p.line([(x,base+21),(x+int((x-900)*.38),960)],shade(floor_col,.69),2)

# Material/process landmarks on the distant plane: each workshop shows where its work goes.
DECOR=(
 ("pennants","kites","hung_cloth","islands","antennas","ribs","flow","towers","vines","mirrors"),
 ("floatline","cranes","portholes","shoal","terraces","nets","foam","roots","frames","tide_marks"),
 ("strata","roots","strata","wells","spores","facets","strata","ripple","terraces","sprouts"),
 ("hung_cloth","drawers","curtains","flues","warp","folios","plates","patterns","pennants","hung_cloth"),
 ("reels","aperture","grooves","stars","mirrors","score","gears","ribbons","rays","orbits"),
 ("warp","flues","sheaves","drawers","ribbons","belts","reels","lines","gutters","rings"),
)

def panorama(p,motif,seed,base,col):
    r=random.Random(seed);edge=mix(col,IRON,.44);light=mix(col,PAPER,.58)
    if motif in ("pennants","floatline","hung_cloth","lines","nets","ribbons"):
        high={"pennants":88,"floatline":base-174,"hung_cloth":133,"lines":50,"nets":148,"ribbons":81}[motif]
        for n in range(-1,4):
            x=n*700-60
            p.line([(x,high),(x+324,high+71),(x+700,high-8)],edge,5,smooth_=True)
            if motif=="lines":
                p.line([(x,high-23),(x+380,high-11),(x+700,high-34)],edge,3);continue
            for j in range(1,8):
                xx=x+j*86;yy=high+64*math.sin(math.pi*j/8)
                if motif=="floatline":
                    p.ell(xx,yy,13,9,GOLD);p.line([(xx,yy+7),(xx+4,yy+56)],edge,2)
                elif motif=="nets":
                    for k in range(5):p.line([(xx-42,yy+k*15),(xx,yy+k*19+15),(xx+44,yy+k*14)],light,2)
                elif motif=="ribbons":
                    p.line([(xx,yy),(xx+15,yy+43),(xx-5,yy+79),(xx+11,yy+111)],(light,PLUM,TEAL)[j%3],7,smooth_=True)
                elif motif=="pennants":p.poly([(xx-24,yy),(xx+25,yy+2),(xx+4,yy+56)],(light,CLAY,GOLD)[j%3])
                else:p.poly([(xx-31,yy),(xx+30,yy+4),(xx+37,yy+104+j%2*34),(xx-26,yy+117)],(light,TEAL,PLUM)[j%3])
    elif motif in ("ribs","frames","ripple","orbits","rings","grooves","flow"):
        if motif=="ribs":
            for x in range(-300,2720,354):
                pts=[(x+209*math.cos(j*math.pi/20),base-120-275*math.sin(j*math.pi/20)) for j in range(21)]
                p.line([(x+209,base-25)]+pts+[(x-209,base-25)],edge,8)
        elif motif=="frames":
            for n in range(6):
                x=-190+n*470
                p.line([(x,base-36),(x+171,base-233),(x+330,base-45)],WOOD,10)
                for j in range(3):p.ell(x+165,base-79,79+j*28,22+j*11,None,edge)
        elif motif=="flow":
            for j in range(7):
                y=base-129-j*39;p.line([(-325,y),(140,y),(517,y-42),(870,y+33),(1320,y-47),(1850,y),(2730,y-15)],light,3,smooth_=True)
        else:
            x={"grooves":1405,"orbits":1110,"rings":1420,"ripple":860}[motif]; y=base-(215 if motif in ("orbits","grooves") else 17)
            for n in range(1,10):
                rx=n*(57 if motif=="grooves" else 85);ry=rx*({"grooves":.56,"orbits":.34,"rings":.11,"ripple":.07}[motif])
                p.ell(x,y,rx,ry,None,edge,a=.63)
                if motif=="orbits":p.circ(x+rx*math.cos(n*1.76),y+ry*math.sin(n*1.76),5+n,GOLD)
    elif motif in ("spores","sprouts","vines","roots","sheaves","shoal","stars","kites","islands"):
        for n in range(20 if motif not in ("stars","shoal") else 74):
            x=r.randrange(-320,2720);y=r.randrange(40,max(41,base-52))
            if motif=="stars":
                p.circ(x,y,r.randint(2,7),PAPER,False)
                if n%5==1:p.line([(x-42,y+29),(x,y),(x+61,y+17)],edge,2)
            elif motif=="shoal":
                p.ell(x,y,14,5,edge);p.poly([(x-11,y),(x-22,y-6),(x-22,y+6)],edge)
            elif motif=="spores":
                p.ell(x,y,17,11,light);p.line([(x+8,y+6),(x+23,y+24),(x+19,y+37)],light,3,smooth_=True)
            elif motif=="kites":
                p.poly([(x-23,y),(x+2,y-31),(x+24,y+3),(x+3,y+41)],light)
                p.line([(x+3,y+41),(x-14,y+64),(x+1,y+83)],edge,2,smooth_=True)
            elif motif=="islands":
                p.curve([(x-62,y),(x-14,y-10),(x+58,y),(x+19,y+25),(x-5,y+46)],edge)
            elif motif in ("sprouts","sheaves"):
                h=r.randint(34,112)
                for k in (-1,0,1):
                    xx=x+k*19;p.line([(x,base),(xx,base-h)],edge,4)
                    p.ell(xx,base-h,7,18,GOLD if motif=="sheaves" else MOSS)
            elif motif=="roots":
                p.line([(x-70,-160),(x+6,32),(x-28,167),(x+25,base-98)],WOOD,12,smooth_=True)
                p.line([(x-22,145),(x-66,203),(x-86,280)],edge,6)
            else:
                p.line([(x,base),(x+5,base-181)],edge,4)
                for j in range(6):p.ell(x+(-1)**j*13,base-24-j*23,19,10,MOSS)
    elif motif in ("towers","flues","antennas","cranes","gutters"):
        for n,x in enumerate(range(-240,2700,443)):
            ht=r.randrange(195,350)
            if motif=="flues":
                p.rect(x,base-ht,52,ht,CLAY);p.rect(x-8,base-ht,68,16,edge)
                for k in range(2,ht//28):p.line([(x,base-k*28),(x+52,base-k*28)],edge,2)
            elif motif=="antennas":
                p.line([(x,base),(x+5,base-ht)],edge,5)
                for j in range(4):p.line([(x-64+j*9,base-ht+j*22),(x+61-j*9,base-ht+j*22)],edge,4)
            elif motif=="gutters":
                p.line([(x-165,base-ht-45),(x+31,base-ht),(x+159,base-ht-31)],TEAL,14);p.line([(x+31,base-ht),(x+31,base-20)],edge,9)
            else:
                p.line([(x-54,base),(x+6,base-ht),(x+64,base)],edge,10)
                reach=144 if motif=="cranes" else 74;p.line([(x-49,base-ht+12),(x+reach,base-ht-23)],edge,8)
                if motif=="cranes":p.line([(x+reach,base-ht-23),(x+reach,base-ht+78)],edge,3)
                else:p.line([(x+reach,base-ht-23),(x+435,base-ht+15)],edge,3)
    elif motif in ("strata","terraces","facets","rays","foam","tide_marks"):
        for n in range(8):
            y=base-18-n*(19 if motif=="strata" else 13)
            if motif=="rays":
                p.poly([(-330,y-280),(-330,y-269),(1740,y+2),(1740,y)],(light,GOLD,TEAL)[n%3],False,a=.40)
            elif motif=="facets":
                x=n*327-190;h=r.randint(75,177)
                p.poly([(x-90,base),(x-70,base-h+22),(x+25,base-h),(x+110,base-13)],edge)
                p.poly([(x+25,base-h),(x+110,base-13),(x+33,base)],GOLD)
            elif motif=="terraces":
                p.poly([(-330,y-18),(140+n*86,y-28),(660+n*75,y+7),(950+n*63,y+15),(-330,y+21)],mix(col,WOOD,n*.07))
            else:
                pts=[(x,y+math.sin(x/(134 if motif=="foam" else 302)+n*.45)*(8 if motif=="foam" else 20)) for x in range(-360,2780,69)]
                p.line(pts,light if motif in ("foam","tide_marks") else edge,3 if motif!="strata" else 6,smooth_=True)
    else:
        # Back-wall collections and work-in-progress: mounted objects, not foreground decals.
        for n,x in enumerate(range(-215,2750,454)):
            y=base-140-(n%2)*49
            if motif in ("portholes","aperture","reels","gears","plates","wells"):
                r0={"portholes":89,"aperture":106,"reels":65,"gears":84,"plates":49,"wells":70}[motif]
                if motif=="wells":p.ell(x,base-20,r0,21,WOOD);p.ell(x,base-23,r0-17,12,INK)
                else:
                    p.circ(x,y,r0,edge)
                    if motif in ("aperture","reels","gears"):ring(p,x,y,r0-7,7 if motif!="gears" else 13,light,10)
                    else:p.circ(x,y,r0-12,GLASS if motif=="portholes" else PAPER);p.circ(x,y,r0-22,None,TEAL)
            elif motif in ("mirrors","folios","patterns","drawers"):
                pole=motif=="mirrors"
                if pole:
                    for xx in (x+20,x+125):
                        stage.block(p,xx,base,7,base-y+13,5,edge)
                stage.block(p,x-7,y+6,172,8,9,edge)
                for j in range(3):
                    xx=x+j*53;h=105+j%2*29
                    p.rect(xx,y-h,46,h,(light,edge,TEAL)[j])
                    if motif=="mirrors":p.line([(xx+6,y-23),(xx+36,y-h+9)],PAPER,3)
                    elif motif=="drawers":
                        for k in range(4):p.rect(xx+4,y-h+6+k*22,37,18,WOOD);p.line([(xx+17,y-h+13+k*22),(xx+28,y-h+13+k*22)],PAPER,2)
                    else:p.line([(xx+5,y-25),(xx+19,y-h+30),(xx+36,y-52)],PAPER,3)
            elif motif=="curtains":
                p.curve([(x-110,-170),(x+110,-170),(x+60,85),(x+14,174),(x-39,285),(x-85,309)],PLUM)
            elif motif=="warp":
                p.line([(x-124,base-215),(x+151,base-215)],WOOD,8)
                for j in range(22):p.line([(x-115+j*11,base-213),(x-107+j*11,base-57+j%3*9)],light,2)
            elif motif=="belts":
                p.line([(x-125,y-112),(x+186,y-9)],edge,18)
                for j in range(7):p.circ(x-111+j*45,y-105+j*15,9,light)
            elif motif=="score":
                for j in range(5):p.line([(x-170,y-50+j*15),(x+250,y-63+j*15)],edge,2)
                for j in range(4):
                    xx=x-70+j*67;yy=y-27+(j%3)*15;p.ell(xx,yy,13,8,edge);p.line([(xx+10,yy),(xx+10,yy-40)],edge,3)
            else:raise KeyError(motif)

def register():
    from . import locations as loc
    def install(index,data):
        key,title,kind,floor,x,height,companion,side,ch=data
        indoor=kind in ("lab","hall","hangar","attic","cave","sea","micro")
        seed=172+index*7
        reg=loc.SC.REG if companion in loc.SC.REG else loc.PR.REG
        if companion not in reg:raise KeyError(companion)
        @loc.layout("atlas_"+key,title,["atlas",kind,"interior" if indoor else "exterior"],
                    floor=floor,spots=dict(left=(435,floor+65),center=(960,floor+80),
                    right=(1515,floor+60),landmark=(x+(240 if x<960 else -240),floor+42)),
                    amb=loc.AMB_INT if indoor else loc.AMB_EXT,interior=indoor)
        def layers(m):
            def far(c):
                base=floor-(55 if indoor else 100+index%4*19)
                horizon(c,m,kind,seed,base)
                # The distant processes read as silhouettes, not a row of foreground signs.
                c.save();c.rectangle(loc.X0,loc.Y0,loc.X1-loc.X0,base-loc.Y0+6);c.clip()
                c.push_group()
                panorama(Pen(c,m["k"],ol=2),DECOR[index//10][index%10],seed,base,BIOMES[kind][0])
                c.pop_group_to_source();c.paint_with_alpha(.40 if indoor else .52);c.restore()
                stage.middle(c,m,kind,base,seed,*BIOMES[kind])
            def near(c):
                c.save();c.translate(x,floor+3);c.scale(height/382,height/382)
                p=Pen(c,m["k"],ol=2.3)
                stage.pool(p,-28,3,259,30,INK,.39)
                stage.pool(p,0,1,187,12,INK,.53)
                stage.landing(p,key,seed)
                PAINTERS[index//10](p,key)
                stage.practical(p,key,m)
                c.restore()
            def sidepiece(c):
                p=Pen(c,m["k"],ol=2)
                stage.yard(p,index,135+seed%80 if side<960 else 1800-seed%80,
                           floor-50-index%4*7,seed)
                stage.pool(p,side-ch*.09,floor-8,ch*.59,ch*.078,INK,.45)
                if companion in ("chain_hanging","lantern_paper","curtain"):
                    stage.hanging(p,companion,side,floor-8,ch)
                loc.put(c,reg,companion,side,floor-8,ch,m)
            return [(.52,far),(.90,sidepiece),(1.,near)]
    for index,data in enumerate(SITES):install(index,data)
