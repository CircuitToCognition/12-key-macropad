"""Low 1U MX cap for the Macro 12. All dimensions are mm. Requires CadQuery 2.x.
Run python make_keycaps.py. XY is stem center; Z=0 is unpressed cap's skirt underside.
The CAD has no switch/plate in it. P1S STLs rest on the flat rear skirt face, socket horizontal.
"""
from pathlib import Path
from math import sqrt
import cadquery as cq
OUT=Path(__file__).resolve().parent
MOUTH=.8  # mouth is recessed IN the skirt
SOCKET_DEPTH=4.05; ROOF=5.85; TOP=7.55
MAX_WIDTH=17.80; INNER=16.05; POST_D=5.45
SPAN=4.22; ARM=1.27  # nominal FDM cut size. Full-scale print; adjust after one-cap test.

def rr(w,r,z):
 return cq.Sketch().rect(w,w).vertices().fillet(r)._faces.Faces()[0].outerWire().translate((0,0,z))

def cross(span,arm,z):
 a=arm/2.; s=span/2.; p=[(-a,-s),(a,-s),(a,-a),(s,-a),(s,a),(a,a),(a,s),(-a,s),(-a,a),(-s,a),(-s,-a),(-a,-a)];return cq.Wire.makePolygon([cq.Vector(x,y,z) for x,y in p],close=True)

def make_keycap(fit=0.0):
 # A long flat section on each skirt wall gives this little part a usable side-printing face.
 w0=rr(17.52,1.38,0);w1=rr(MAX_WIDTH,1.48,.17); w2=rr(MAX_WIDTH,1.48,4.35)
 low=cq.Solid.makeLoft([w0,w1,w2],ruled=True)
 deck=[(4.35,17.80,1.48),(5.30,17.77,1.50),(5.85,17.68,1.53),(6.40,17.42,1.63),(6.90,16.92,1.79),(7.23,16.34,1.91),(7.46,15.59,2.02),(7.55,14.90,2.05)]
 upper=cq.Solid.makeLoft([rr(w,r,z) for z,w,r in deck],ruled=False)
 body=low.fuse(upper)
 # Spherical thumb/fingertip dish: smooth continuous curve, 11.6 across x 0.45 deep.
 rd=5.8; dep=.45; sphere_r=(rd*rd+dep*dep)/(2*dep)
 ball=cq.Solid.makeSphere(sphere_r,cq.Vector(0,0,TOP+sphere_r-dep),dir=cq.Vector(1,0,0),angleDegrees1=-90,angleDegrees2=90)
 body=body.cut(ball)
 # Straight cavity around whole stationary switch housing, including a possible 180-degree switch orientation.
 cavity=cq.Solid.makeLoft([rr(INNER,.69,-.02),rr(INNER,.69,ROOF)],ruled=True)
 body=body.cut(cavity)
 post=cq.Solid.makeCylinder(POST_D/2,ROOF+.02-MOUTH,cq.Vector(0,0,MOUTH))
 body=body.fuse(post)
 # Full CHERRY-compatible socket depth; 2.62 mm straight FDM gripping section after lead-in,
 # then a relieved end to avoid gripping the whole length and trapping a longer male cross.
 sp=SPAN+fit; arm=ARM+fit
 pocket_wires=[cross(sp+.28,arm+.28,MOUTH-.011),cross(sp,arm,MOUTH+.30),cross(sp,arm,MOUTH+2.92),cross(sp+.10,arm+.12,MOUTH+3.12),cross(sp+.10,arm+.12,MOUTH+SOCKET_DEPTH)]
 pocket=cq.Solid.makeLoft(pocket_wires,ruled=True)
 return body.cut(pocket).clean()

def on_print_side(part):
 s=part.rotate((0,0,0),(1,0,0),90);return s.translate((0,0,MAX_WIDTH/2))

def stl(part,name):cq.exporters.export(part,str(OUT/name),tolerance=.022,angularTolerance=.12)

def twelve(side):
 batch=cq.Compound.makeCompound([side.translate(((col-1)*26,(row-1.5)*16,0)) for row in range(4) for col in range(3)])
 assert len(batch.Solids())==12;return batch

if __name__=='__main__':
 k=make_keycap(); assert len(k.Solids())==1 and k.isValid()
 stl(k,'MX_1U_display_upright.stl'); print('nominal cap [mm]',MAX_WIDTH,MAX_WIDTH,TOP,'volume [mm³]',k.Volume(),flush=True)
 f=OUT/'MX_1U_keycap.step';cq.exporters.export(k,str(f));re=cq.importers.importStep(str(f)).val();assert re.isValid() and len(re.Solids())==1
 # Worst case: tip bottoms in the socket, with no shoulder support. Full-down clearance
 # check vs a conservative 15.6-square housing reaching plate+6.6; exclude slider/post interface.
 z_up=10.2-(MOUTH+SOCKET_DEPTH); z_down=z_up-4.0
 housing=cq.Solid.makeBox(15.6,15.6,6.6,cq.Vector(-7.8,-7.8,0)); guided_zone=cq.Solid.makeCylinder(POST_D/2+.001,7.0,cq.Vector(0,0,0))
 static=housing.cut(guided_zone); inter=k.translate((0,0,z_down)).intersect(static);print('limits: skirt',z_up,z_down,'bottom-out roof',z_down+ROOF,'interference',inter.Volume(),flush=True);assert inter.Volume()<1e-7
 side=on_print_side(k);stl(side,'MX_1U_single_test.stl')
 # May override ARM/SPAN or fit argument instead of scaling the entire keycap.
 loose=make_keycap(.08); assert loose.isValid() and len(loose.Solids())==1; stl(on_print_side(loose),'MX_1U_single_looser.stl')
 # 12 physically separate objects, generous spacing for 3mm brims and easy removal.
 stl(twelve(side),'MX_1U_12_keys.stl')
 stl(twelve(on_print_side(loose)),'MX_1U_12_keys_looser.stl')
