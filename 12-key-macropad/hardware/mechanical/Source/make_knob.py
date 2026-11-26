"""Knurled EC11 push encoder knob + exact fit coupon. Units mm, assembly Z up.
Run: python make_knob.py (CadQuery 2.x). FDM STLs are flat crown face down.
"""
from pathlib import Path
from math import cos,sin,radians
import cadquery as cq

OUT=Path(__file__).resolve().parent
SHAFT_MM=5.90                # reported major diameter over round knurl
BORE_OFFSET_MM=0.00          # add 0.10, for example, for a looser printed fit
BORE_D=SHAFT_MM+BORE_OFFSET_MM
H=14.0; OD=20.0; POCKET_D=15.4; POCKET_Z=4.0
SOCKET_ROOT_Z=10.6           # length of independently compliant finger = 6.6 mm
SOCKET_END_Z=12.2            # 8.2 mm deep from pocket roof to dead end
FINGER_D=8.35; GROOVE_D=10.5; SLOT=0.8
# Flute rotary body: gentle fillets at the skirt and crown.
def blank():
 w=(cq.Workplane('XZ').moveTo(0,0).lineTo(9.0,0)
    .threePointArc((9.70710678,0.29289322),(10.0,1.0)).lineTo(10.0,12.0)
    .threePointArc((9.41421356,13.41421356),(8.0,14.0)).lineTo(0,14.0).close())
 return w.revolve(360,(0,0),(0,1)).val()
def cyl(radius,base,height):return cq.Solid.makeCylinder(radius,height,cq.Vector(0,0,base))

def socket_cut(body,gauge=False):
 # Gauge trimmed to z=3.2 and 13.1; inner functional surface is identical.
 body=body.cut(cyl(POCKET_D/2,-0.1,POCKET_Z+0.1)) if not gauge else body
 bore=cyl(BORE_D/2,POCKET_Z-0.001,SOCKET_END_Z-POCKET_Z+0.001)
 body=body.cut(bore)
 # Funnel at finger tips eases the first push onto the knurl.
 body=body.cut(cq.Solid.makeCone(BORE_D/2+0.45,BORE_D/2,0.55,cq.Vector(0,0,POCKET_Z-0.001)))
 # Open outer clearance makes the bore act as a split collet, not a rigid tube.
 groove=cyl(GROOVE_D/2,POCKET_Z-0.002,SOCKET_ROOT_Z-POCKET_Z+0.002).cut(cyl(FINGER_D/2,POCKET_Z-0.003,SOCKET_ROOT_Z-POCKET_Z+0.004))
 body=body.cut(groove)
 for a in (0,120,240):
  sl=cq.Solid.makeBox(GROOVE_D/2-0.15,SLOT,SOCKET_ROOT_Z-POCKET_Z+0.002,cq.Vector(0,-SLOT/2,POCKET_Z-0.002))
  body=body.cut(sl.rotate((0,0,0),(0,0,1),a))
 return body.clean()

knob=blank()
# Continuous shoulder/rim at each end; vertical grooves are rounded at both ends.
flute=(cq.Workplane('XY').workplane(offset=1.15).circle(1.50).extrude(11.7)
       .edges('%CIRCLE').fillet(0.8).val())
for i in range(16):
 a=radians(360*i/16); x,y=10.70*cos(a),10.70*sin(a)
 knob=knob.cut(flute.translate((x,y,0)))
# Shallow top concentric highlight, no arbitrary pointer on an endless encoder.
groove=cyl(5.75,13.7,.4).cut(cyl(5.1,13.69,.42));knob=knob.cut(groove)
knob=socket_cut(knob)
gauge=socket_cut(cyl(6.6,POCKET_Z,13.2-POCKET_Z),gauge=True)

def check(s):
 assert len(s.Solids())==1 and s.isValid() and s.Volume()>100

def print_crown_down(s):
 s=s.rotate((0,0,0),(1,0,0),180); return s.translate((0,0,-s.BoundingBox().zmin))
if __name__=='__main__':
 for s in (knob,gauge):check(s)
 cq.exporters.export(knob,str(OUT/'Volume_knob.step'))
 reloaded=cq.importers.importStep(str(OUT/'Volume_knob.step')).val();check(reloaded)
 for s,name in ((knob,'Volume_knob'),(gauge,'Shaft_fit_gauge')):
  cq.exporters.export(print_crown_down(s),str(OUT/f'{name}.stl'),tolerance=0.025,angularTolerance=0.10)
  print(name,round(s.Volume(),3),'mm^3', len(s.Faces()),'faces')
