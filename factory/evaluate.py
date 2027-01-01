"""기준 형상과의 비교 지표. 정의는 docs/EVALUATION.md 참고.

아직 없는 것: 좌표계 정렬(회전 탐색·ICP), Volume IoU, LPIPS.
따라서 두 메시는 같은 좌표계에 있어야 한다.
"""
import numpy as np
import trimesh
from scipy.spatial import cKDTree

TAUS = (0.01, 0.005)


def _sample(mesh, count, seed):
    points, faces = trimesh.sample.sample_surface(mesh, count, seed=seed)
    return np.asarray(points), np.asarray(mesh.face_normals[faces])


def evaluate(reference, predicted, count=100_000, seed=0):
    """기준 bounding box의 최장변을 1로 보고 지표를 계산한다."""
    scale = 1.0 / reference.extents.max()
    a, na = _sample(reference, count, seed)
    b, nb = _sample(predicted, count, seed + 1)
    d_ab, i_ab = cKDTree(b).query(a)
    d_ba, i_ba = cKDTree(a).query(b)
    d_ab, d_ba = d_ab * scale, d_ba * scale
    result = {
        "points": count,
        "seed": seed,
        "chamfer_l1": float(d_ab.mean() + d_ba.mean()),
        # 부호를 유지한다. 뒤집힌 면은 음수가 된다.
        "normal_consistency": float(
            0.5 * ((na * nb[i_ab]).sum(1).mean() + (nb * na[i_ba]).sum(1).mean())
        ),
    }
    for tau in TAUS:
        precision, recall = (d_ba < tau).mean(), (d_ab < tau).mean()
        total = precision + recall
        result[f"fscore@{tau}"] = float(2 * precision * recall / total) if total else 0.0
    return result
