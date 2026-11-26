"""Rounded Macro 12 enclosure. All units are mm. PCB lower-left = (0,0), USB = +Y.
Requires CadQuery 2.7.x. Place Volume_knob.step next to this file, then run
python make_case.py to generate the enclosure and 12-keycap STEP and oriented printable STLs.
"""
from pathlib import Path
import math, sys
import cadquery as cq
from cadquery import Vector as V
HERE=Path(__file__).resolve().parent
OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE/'build'
RAW=OUT/'raw'; STL=OUT/'kit'/'Print'; CAD=OUT/'kit'/'CAD'
for d in (RAW,STL,CAD): d.mkdir(exist_ok=True, parents=True)

PCB_W=61.214; PCB_L=99.695; PCB_T=1.60
PCB_BOTTOM=9.0                   # underside of main PCB above case exterior bottom
ENC_SHOULDER=6.50                # ESTIMATE: PCB top to bushing shoulder
ENC_THREAD_CLEAR=7.4             # reported thread major OD 6.7
USB_CENTER_DROP=2.76096          # exact module STEP axis below host underside, flat solder mounting
# Outside of the metal rim, not the inner plug cavity. No X/Z allowance.
USB_RIM_W=8.940; USB_RIM_H=3.160; USB_RIM_R=1.280
USB_FACE_Y=100.88666             # face plane in assembled PCB coordinates
USB_WEB=0.85; USB_SPLIT_HALF=16.0
MX_APERTURE=14.0
PCB_TOP=PCB_BOTTOM+PCB_T; PLATE_Z=PCB_TOP+5.0; KEY_SKIN=1.5
PLATE_BOTTOM=PLATE_Z-KEY_SKIN
SEAM=PLATE_BOTTOM-0.8
FLOOR=2.20
CASE_CX=PCB_W/2; FORE=-8.5; AFT=PCB_L+5.8; CASE_CY=(AFT+FORE)/2
W=PCB_W+22.8; L=AFT-FORE; CORNER=5.8; WALL=2.4
ANGLE=6.0; RISE=5.0             # degrees and world Z after rotating around +X
SOLE=.8; FLOOR_TOP=3.2         # table z=0 when the cured feet stand 0.8 mm proud
M2_OD=6.6; M2_PILOT=3.2; M2_DEPTH=5.2
FEET=[(a,b) for a in (1.0,PCB_W-1.0) for b in (1.7,96.4)]
def mount(q):return q.rotate((0,0,0),(1,0,0),ANGLE).translate((0,0,RISE))
def unmount(q):return q.translate((0,0,-RISE)).rotate((0,0,0),(1,0,0),-ANGLE)
def above(z):return cq.Solid.makeBox(180,210,100,V(-65,-45,z))

HARDWARE=[(3.556,95.758),(59.182,96.901),(59.055,1.778),(2.032,1.397)]
SUPPORT=[(40.132,18.288),(21.463,56.134)]
KEYS=[(x,y) for x in [11.49096,30.5409346,49.5908838] for y in [9.83996,28.8899092,47.9398838,66.9898584]]
EC=(51.054,88.9); USB_X=31.25209
ENC_PANEL_T=1.5
BEZEL_TOP=PCB_TOP+ENC_SHOULDER+ENC_PANEL_T
KNOB_REST=1.7
COVER_FIX=[(x,y) for x in (-4.60,PCB_W+4.60) for y in (13.5,84.0)]
# ruthex RX-M3x5.7 brass case inserts. Housing pilots are measured from the
# flat post end. Do not scale the opening from the nominal thread diameter.
POST_FACE=7.30; POST_OD=8.40; INSERT_PILOT=4.00; INSERT_DEPTH=6.80
INSERT_OD=4.60; INSERT_LEN=5.70; SHELL_SCREW_LEN=10.0
CASE_PASS=3.40; HEAD_SEAT=3.20; HEAD_RECESS_D=6.20
def rect(x,y,w,l,r,z,h):
 wp=cq.Workplane('XY',origin=(x,y,z)).rect(w,l).extrude(h)
 if r:wp=wp.edges('|Z').fillet(r)
 return wp.val()
def cyl(x,y,r,z,h):
 return cq.Solid.makeCylinder(r,h,V(x,y,z))
def cut_many(s,ls):return s.cut(*ls).clean()
def add_many(s,ls):return s.fuse(*ls).clean()
def zedge_round(s,z,r):
 edges=[e for e in s.Edges() if abs(e.BoundingBox().zmin-z)<1e-6 and abs(e.BoundingBox().zmax-z)<1e-6]
 return s.fillet(r,edges).clean()
def boxz(x,y,w,l,z,h):return rect(x,y,w,l,0,z,h)
def rear_beyond(z,h,kind='outside',inset=0):
 # True curve in XY: the whole middle of the rear wall steps smoothly forward
 # to the metal face. No oversized cable pocket or tunnel on the exterior.
 w=USB_X
 if kind=='outside': outer_y=PCB_L+5.8-inset; center_y=USB_FACE_Y-inset
 else: outer_y=PCB_L+5.8-WALL-inset; center_y=USB_FACE_Y-USB_WEB-inset
 return (cq.Workplane('XY',origin=(0,0,z)).moveTo(-22,outer_y).lineTo(w-26,outer_y)
  .bezier([(w-21.33,outer_y),(w-16.67,center_y),(w-12,center_y)],includeCurrent=True)
  .lineTo(w+12,center_y)
  .bezier([(w+16.67,center_y),(w+21.33,outer_y),(w+26,outer_y)],includeCurrent=True)
  .lineTo(PCB_W+22,outer_y).lineTo(PCB_W+22,PCB_L+20).lineTo(-22,PCB_L+20)
  .close().extrude(h).val())
def port_tool():
 z=PCB_BOTTOM-USB_CENTER_DROP
 # Entire rim (including its 0.600 mm vertical flats) matches the STEP.
 return (cq.Workplane('XZ',origin=(USB_X,PCB_L+9,z)).rect(USB_RIM_W,USB_RIM_H)
         .extrude(12).edges('|Y').fillet(USB_RIM_R).val())
def wall_strip(z,h):
 return rear_beyond(z,h,'inside').cut(rear_beyond(z-.1,h+.2)).clean()
def glue_bowl(x,y):
 # Revolved glue reservoir with a small retention lip. Mild taper up to a
 # 2.4-mm-wide central bridge when printed base-down; no support in the pocket.
 z=SOLE
 q=(cq.Workplane('XZ').moveTo(0,z-.2).lineTo(6,z-.2).lineTo(6,z+.25)
    .threePointArc((6.02,z+.40),(6.20,z+.55))
    .threePointArc((4.50,z+1.60),(1.20,z+2.20))
    .lineTo(0,z+2.20).close().revolve(360,(0,0),(0,1)).val())
 return q.translate((x,y,0))

def body_shell():
 # Hollow wedge: flat world floor with a continuous wall up to the 6-degree
 # split. There is no elevated sheet or bridged cavity underneath this base.
 ext=rect(CASE_CX,CASE_CY,W,L,CORNER,-28,SEAM+28)
 ext=ext.cut(rear_beyond(-29,SEAM+30))
 ext=mount(ext).intersect(above(SOLE)).clean()
 ext=zedge_round(ext,SOLE,1.45)
 void=rect(CASE_CX,CASE_CY,W-2*WALL,L-2*WALL,CORNER-WALL,-29,SEAM+31)
 void=void.cut(rear_beyond(-30,SEAM+33,'inside'))
 inside=mount(void).intersect(above(FLOOR_TOP))
 s=ext.cut(inside)
 # Screw seats and bores follow the PCB normal. The tool-access depth varies,
 # leaving identical grip and engagement for the four M3 x 10 screws.
 posts=[]; cuts=[]
 for x,y in COVER_FIX:
  posts.append(cyl(x,y,POST_OD/2,-28,POST_FACE+28))
  cuts.extend([cyl(x,y,CASE_PASS/2,-30,POST_FACE+30.2),
               cyl(x,y,HEAD_RECESS_D/2,-31,HEAD_SEAT+31),
               cyl(x,y,POST_OD/2+.25,POST_FACE,SEAM-POST_FACE+.1)])
 for x,y in HARDWARE:
  posts.append(cyl(x,y,M2_OD/2,-28,PCB_BOTTOM+28))
  cuts.append(cyl(x,y,M2_PILOT/2,PCB_BOTTOM-M2_DEPTH,M2_DEPTH+.2))
 for x,y in SUPPORT:
  posts.extend([cyl(x,y,2.35,-26,PCB_BOTTOM+26),
                cyl(x,y,3.15,-28,PCB_BOTTOM-3.0+28)])
 split=PCB_BOTTOM-USB_CENTER_DROP
 cuts.extend([port_tool(),boxz(USB_X,PCB_L+5,2*(USB_SPLIT_HALF+.18),12.4,split,20)])
 towers=mount(cq.Compound.makeCompound(posts)).intersect(above(FLOOR_TOP-.35))
 s=s.fuse(*towers.Solids()).clean()
 s=cut_many(s,[mount(tool) for tool in cuts])
 # Feet are integral pockets in a flat printing surface. Each has a thick
 # backing inside the enclosure, leaving >=2.2 mm above the recessed bowl.
 s=add_many(s,[cyl(x,y,7.0,FLOOR_TOP-.30,2.35) for x,y in FEET])
 s=cut_many(s,[glue_bowl(x,y) for x,y in FEET])
 return s

def lid_shell():
 # 0.15 mm external inset gives the seam a fine break. Flat key skin at clip interface.
 outer=rect(CASE_CX,CASE_CY,W-.3,L-.3,CORNER-.15,SEAM,PLATE_Z-SEAM)
 outer=outer.cut(rear_beyond(SEAM-.1,PLATE_Z-SEAM+.2,inset=.15)).clean()
 outer=zedge_round(outer,PLATE_Z,.8)
 inner=rect(CASE_CX,CASE_CY,W-2*WALL-.5,L-2*WALL-.5,CORNER-WALL-.25,SEAM-.2,PLATE_BOTTOM-SEAM+.2)
 inner=inner.cut(rear_beyond(SEAM-.3,PLATE_BOTTOM-SEAM+.5,'inside',.25))
 slab=outer.cut(inner)
 pillars=[];holes=[]
 split=PCB_BOTTOM-USB_CENTER_DROP
 tongue=wall_strip(split,PLATE_BOTTOM-split+.40).intersect(boxz(USB_X,PCB_L+5,2*USB_SPLIT_HALF,12.4,split-.1,20))
 pillars.append(tongue)
 holes.append(port_tool())
 for x,y in COVER_FIX:
  pillars.append(cyl(x,y,POST_OD/2,POST_FACE,PLATE_BOTTOM-POST_FACE+.55))
  holes.append(cyl(x,y,INSERT_PILOT/2,POST_FACE-.1,INSERT_DEPTH+.1))
 # Four solid edge guides register the lid without narrowing any insert pocket.
 inside_x=W/2-WALL; inside_y=L/2-WALL
 for sign in (-1,1):
  pillars.append(rect(CASE_CX+sign*(inside_x-1.05),45,1.5,6,.44,SEAM-1.4,PLATE_BOTTOM-SEAM+1.7))
  # Put the rear guide away from the recessed middle of the USB wall.
  pillars.append(rect(15 if sign<0 else 2,CASE_CY+sign*(inside_y-1.05),6,1.5,.44,SEAM-1.4,PLATE_BOTTOM-SEAM+1.7))
 # Openings in surface for a slim screwdriver and PCB screw to pass through.
 holes+=[cyl(x,y,2.42,PLATE_BOTTOM-2,5) for x,y in HARDWARE]
 holes+=[boxz(x,y,MX_APERTURE,MX_APERTURE,PLATE_BOTTOM-2,5) for x,y in KEYS]
 holes.append(rect(*EC,16,16,1.35,PLATE_BOTTOM-2,5))   # entire EC11 BODY can pass
 # Rear-left control detail: three shallow molded flutes; removable via this loop.
 for i,length in enumerate((16.0,12.0,8.0)):
  holes.append(rect(7+length/2,89.7-i*2.4,length,1.05,.49,PLATE_Z-.35,.65))
 return cut_many(add_many(slab,pillars),holes)

def bezel():
 # Stepped saucer centered on the EC11. Full cavity to bushing shoulder, so the
 # encoder case sits in the deck instead of hitting the underside of the plate.
 x,y=EC
 h=BEZEL_TOP-PLATE_Z
 if h<=ENC_PANEL_T+.05:raise ValueError('Encoder shoulder must be above switch plate; adapt the cap for a lower body')
 b=cyl(x,y,12.15,PLATE_Z,h)
 b=zedge_round(b,BEZEL_TOP,.7)
 cavity=rect(x,y,16.4,16.4,1.55,PLATE_Z-.20,h-ENC_PANEL_T+.20)
 return cut_many(b,[cavity,cyl(x,y,ENC_THREAD_CLEAR/2,PLATE_Z-.1,h+.2)])
def oriented(shape,invert):
 if invert:shape=shape.rotate((0,0,0),(1,0,0),180)
 bb=shape.BoundingBox()
 return shape.translate((-(bb.xmax+bb.xmin)/2,-(bb.ymax+bb.ymin)/2,-bb.zmin))

def export_stl(q,path):
 cq.exporters.export(q,str(path),tolerance=.028,angularTolerance=.115)
def norm(q,flip=False):return oriented(q,flip)
def insert_test():
 # Standalone joints: the head seat, insert pocket and grip of the actual case.
 # A 1.6-mm surrogate PCB lets the second pair check the M2 x 6 screw too.
 t=rect(0,0,14,14,2,0,HEAD_SEAT+1).fuse(cyl(0,0,POST_OD/2,0,POST_FACE))
 t=cut_many(t,[cyl(0,0,CASE_PASS/2,-.1,POST_FACE+.2),cyl(0,0,HEAD_RECESS_D/2,-.1,HEAD_SEAT+.1)])
 l=rect(0,0,14,14,2,PLATE_Z-1.5,1.5).fuse(cyl(0,0,POST_OD/2,POST_FACE,PLATE_Z-POST_FACE-.5))
 l=l.cut(cyl(0,0,INSERT_PILOT/2,POST_FACE-.1,INSERT_DEPTH+.1))
 m=rect(0,0,11,11,1.3,0,2).fuse(cyl(0,0,M2_OD/2,0,7.0))
 m=m.cut(cyl(0,0,M2_PILOT/2,7.0-M2_DEPTH,M2_DEPTH+.1))
 dummy=rect(0,0,10,10,1.2,0,1.60).cut(cyl(0,0,1.016,-.1,2))
 return cq.Compound.makeCompound([norm(t).translate((-24,0,0)),norm(l,True).translate((-7,0,0)),
  norm(m).translate((8,0,0)),norm(dummy).translate((21,0,0))])
if __name__=='__main__':
 tray=body_shell(); plate0=lid_shell(); bezel0=bezel()
 knob0=cq.importers.importStep(str(HERE/'Volume_knob.step')).val().translate((*EC,BEZEL_TOP+KNOB_REST))
 solids={'Tray':tray,'Plate':mount(plate0),'Encoder_bezel':mount(bezel0),'Knob':mount(knob0)}
 assembly=cq.Assembly(name='Macro12_Wedge')
 colors={'Tray':(.14,.20,.23),'Plate':(.14,.38,.41),'Encoder_bezel':(.13,.22,.24),'Knob':(.82,.49,.23)}
 for label,q in solids.items():
  assert q.isValid() and len(q.Solids())==1,(label,q.isValid(),len(q.Solids()))
  assembly.add(q,name=label,color=cq.Color(*colors[label]))
  export_stl(q,RAW/(label+'.stl'))
  print(label, q.Volume(), flush=True)
 for label,q,flip in [('Tray',tray,False),('Plate',plate0,True),('Encoder_bezel',bezel0,True),('Volume_knob',knob0,True)]:
  export_stl(norm(q,flip),STL/(label+'.stl'))
 # Mount twelve independent solids from the same reusable keycap shape.
 cap_file=HERE/'MX_1U_keycap.step'
 if not cap_file.is_file(): raise FileNotFoundError('Run make_keycaps.py in the same directory first.')
 if cap_file.is_file():
  cap=cq.importers.importStep(str(cap_file)).val()
  for i,(x,y) in enumerate(KEYS):
   q=mount(cap.translate((x,y,PLATE_Z+5.8)))
   assembly.add(q,name=f'Keycap_{i+1:02d}',color=cq.Color(.84,.83,.77))
 assembly.save(str(CAD/'Macro_12_Wedge.step'))
 for a,b in [('Tray','Plate'),('Plate','Encoder_bezel'),('Encoder_bezel','Knob')]:
  iv=solids[a].intersect(solids[b]).Volume()
  assert iv<.00001,(a,b,iv)
 section=boxz(CASE_CX,101,105,47,-31,86)
 rear_t=norm(tray.intersect(mount(section))); rear_l=norm(plate0.intersect(section),True)
 single=rect(0,0,21,21,1.5,0,KEY_SKIN).cut(boxz(0,0,MX_APERTURE,MX_APERTURE,-.1,KEY_SKIN+.2))
 job=cq.Compound.makeCompound([rear_t.translate((0,-21,0)),rear_l.translate((0,21,0)),single.translate((59,-21,0))])
 export_stl(job,STL/'Rear_fit_test_and_MX_sample.stl')
 export_stl(insert_test(),STL/'Insert_fit_test.stl')
 for tag,y in [('front',FORE),('rear',AFT)]:
  print(tag,'nominal deck height incl glue',math.sin(math.radians(ANGLE))*y+math.cos(math.radians(ANGLE))*PLATE_Z+RISE)
