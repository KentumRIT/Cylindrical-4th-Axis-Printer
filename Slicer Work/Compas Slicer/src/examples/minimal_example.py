from pathlib import Path
from compas.datastructures import Mesh
from compas_slicer.slicers import PlanarSlicer
from compas_slicer.print_organization import PlanarPrintOrganizer

# Load a mesh
script_dir = Path(__file__).parent                  # grab directory this script is within
mesh = Mesh.from_obj(str(script_dir / "swept_arc.obj"))

# Slice with 2mm layer height
slicer = PlanarSlicer(mesh, layer_height=2.0)
slicer.slice_model()

# Create printpoints
organizer = PlanarPrintOrganizer(slicer)
organizer.create_printpoints()

# Export
organizer.printout_info()