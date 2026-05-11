import pinocchio as pin
from pinocchio.visualize import MeshcatVisualizer

urdf_path = r"C:\Users\XYZ\Desktop\Napredna robotika\example-robot-data\robots\panda_description\urdf\panda.urdf"

mesh_dir = r"C:\Users\XYZ\Desktop\Napredna robotika"

model, collision_model, visual_model = pin.buildModelsFromUrdf(
    urdf_path,
    mesh_dir
)

viz = MeshcatVisualizer(model, collision_model, visual_model)

viz.initViewer()
viz.loadViewerModel()

q = pin.neutral(model)
viz.display(q)

input("Radi!")