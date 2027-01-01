"""메시 읽기·쓰기. 문제가 있는 입력은 MeshError로 알린다."""
from pathlib import Path

import numpy as np
import trimesh

SUPPORTED = {".glb", ".obj", ".ply", ".stl"}
MAX_BYTES = 500 * 1024 * 1024


class MeshError(ValueError):
    pass


def load_mesh(path):
    path = Path(path)
    if path.suffix.lower() not in SUPPORTED:
        raise MeshError(f"지원하지 않는 형식입니다: {path.suffix or '(확장자 없음)'}")
    if not path.is_file():
        raise MeshError(f"파일이 없습니다: {path}")
    size = path.stat().st_size
    if size == 0:
        raise MeshError("빈 파일입니다")
    if size > MAX_BYTES:
        raise MeshError("파일이 500MB를 넘습니다")
    try:
        mesh = trimesh.load(path, force="mesh")
    except Exception as error:
        raise MeshError(f"파일을 읽지 못했습니다: {error}") from error
    check_mesh(mesh)
    return mesh


def check_mesh(mesh):
    if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
        raise MeshError("면이 없는 파일입니다")
    if not np.isfinite(mesh.vertices).all():
        raise MeshError("NaN 또는 무한대 좌표가 있습니다")


def export_glb(mesh, path):
    """GLB로 저장한 뒤 다시 읽어 면 수와 크기가 유지되는지 검사한다."""
    path = Path(path)
    if path.suffix.lower() != ".glb":
        raise MeshError("출력 파일 확장자는 .glb여야 합니다")
    check_mesh(mesh)
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path)
    reloaded = load_mesh(path)
    if len(reloaded.faces) != len(mesh.faces):
        raise MeshError("재로딩 후 면 수가 달라졌습니다")
    if not np.allclose(reloaded.bounds, mesh.bounds, atol=1e-5 * max(1.0, mesh.extents.max())):
        raise MeshError("재로딩 후 크기가 달라졌습니다")
    return reloaded
