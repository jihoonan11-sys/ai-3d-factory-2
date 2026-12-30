"""메시 건전성 검사. 형상 정확도가 아니라 구조 상태를 본다."""
import numpy as np
from trimesh.graph import connected_components


def analyze(mesh):
    components = connected_components(mesh.face_adjacency, nodes=np.arange(len(mesh.faces)), min_len=1)
    return {
        "vertices": int(len(mesh.vertices)),
        "faces": int(len(mesh.faces)),
        "watertight": bool(mesh.is_watertight),
        "winding_consistent": bool(mesh.is_winding_consistent),
        "components": len(components),
        "degenerate_faces": int((~mesh.nondegenerate_faces()).sum()),
        "extents": [float(x) for x in mesh.extents],
    }
