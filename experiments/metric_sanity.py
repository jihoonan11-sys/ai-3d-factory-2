"""평가 지표의 샘플링 노이즈 바닥값 확인. AI 모델은 사용하지 않는다.

같은 구(sphere)를 두 번 따로 샘플링해도 Chamfer Distance는 0이 아니다.
이 바닥값보다 작은 모델 간 차이는 의미가 없다.
"""
import numpy as np
import trimesh
from scipy.spatial import cKDTree


def sample(mesh, n, seed):
    points, face_idx = trimesh.sample.sample_surface(mesh, n, seed=seed)
    return np.asarray(points), mesh.face_normals[face_idx]


def metrics(gt, pred, n, tau):
    a, na = sample(gt, n, seed=0)
    b, nb = sample(pred, n, seed=1)
    d_ab, i_ab = cKDTree(b).query(a)
    d_ba, i_ba = cKDTree(a).query(b)
    precision, recall = (d_ba < tau).mean(), (d_ab < tau).mean()
    f = 0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)
    nc = 0.5 * (np.abs((na * nb[i_ab]).sum(1)).mean() + np.abs((nb * na[i_ba]).sum(1)).mean())
    return d_ab.mean() + d_ba.mean(), f, nc  # CD = 양방향 L1 평균의 합


if __name__ == "__main__":
    gt = trimesh.creation.icosphere(subdivisions=4, radius=0.5)
    print("case,n_points,chamfer_l1,fscore@0.01,normal_consistency")
    for n in (2_000, 10_000, 100_000):
        for name, scale in (("identical", 1.0), ("scaled_1pct", 1.01), ("scaled_5pct", 1.05)):
            pred = gt.copy()
            pred.apply_scale(scale)
            cd, f, nc = metrics(gt, pred, n, tau=0.01)
            print(f"{name},{n},{cd:.5f},{f:.4f},{nc:.4f}")
