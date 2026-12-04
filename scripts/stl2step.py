# STL (malha) -> STEP sólido para a skill fea: costura os triângulos e funde os coplanares em faces de verdade. Uso: cad run stl2step.py peca.stl peca.step
import sys
from OCP.StlAPI import StlAPI_Reader
from OCP.TopoDS import TopoDS_Shape, TopoDS
from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing, BRepBuilderAPI_MakeSolid
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.TopAbs import TopAbs_SHELL, TopAbs_FACE
from OCP.TopExp import TopExp_Explorer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
src, dst = sys.argv[1], sys.argv[2]
s = TopoDS_Shape(); StlAPI_Reader().Read(s, src)
sew = BRepBuilderAPI_Sewing(1e-3); sew.Add(s); sew.Perform()
ex = TopExp_Explorer(sew.SewedShape(), TopAbs_SHELL)
solid = BRepBuilderAPI_MakeSolid(TopoDS.Shell(ex.Current())).Solid()
u = ShapeUpgrade_UnifySameDomain(solid, True, True, False); u.Build(); out = u.Shape()
p = GProp_GProps(); BRepGProp.VolumeProperties_s(out, p)
n = 0; e = TopExp_Explorer(out, TopAbs_FACE)
while e.More(): n += 1; e.Next()
print(src, "volume", round(p.Mass()/1000, 1), "cm3, faces", n)
w = STEPControl_Writer(); w.Transfer(out, STEPControl_AsIs); w.Write(dst)
