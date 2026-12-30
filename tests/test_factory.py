import numpy as np
import pytest
import trimesh

from factory.__main__ import main
from factory.analyze import analyze
from factory.evaluate import evaluate
from factory.io import MeshError, export_glb, load_mesh


def sphere(radius=0.5):
    return trimesh.creation.icosphere(subdivisions=4, radius=radius)


def test_analyze_sphere():
    report = analyze(sphere())
    assert report["watertight"] and report["components"] == 1
    assert report["degenerate_faces"] == 0


def test_analyze_detects_hole_and_two_parts():
    hole = sphere()
    hole.update_faces(np.arange(len(hole.faces)) != 0)
    assert not analyze(hole)["watertight"]
    two = trimesh.util.concatenate([sphere(), sphere().apply_translation([3, 0, 0])])
    assert analyze(two)["components"] == 2


def test_identical_shape_scores_high():
    result = evaluate(sphere(), sphere())
    assert result["fscore@0.01"] > 0.99
    assert result["chamfer_l1"] < 0.007


def test_known_offset_increases_chamfer():
    # 반지름 차이 0.025 -> 양방향 합은 약 0.05 (지름 1로 정규화)
    result = evaluate(sphere(), sphere(0.525))
    assert result["chamfer_l1"] == pytest.approx(0.05, abs=0.003)
    assert result["fscore@0.01"] == 0.0


def test_scale_invariance():
    big = evaluate(sphere(5.0), sphere(5.25))
    small = evaluate(sphere(0.5), sphere(0.525))
    assert big["chamfer_l1"] == pytest.approx(small["chamfer_l1"], rel=0.02)


def test_flipped_normals_are_negative():
    flipped = sphere()
    flipped.invert()
    assert evaluate(sphere(), flipped, count=20_000)["normal_consistency"] < -0.99


def test_glb_round_trip(tmp_path):
    reloaded = export_glb(sphere(), tmp_path / "a.glb")
    assert len(reloaded.faces) == len(sphere().faces)


@pytest.mark.parametrize(
    "name,content",
    [("empty.glb", b""), ("broken.glb", b"not a mesh"), ("image.png", b"x"), ("points.obj", b"v 0 0 0\n")],
)
def test_bad_input_is_rejected(tmp_path, name, content):
    path = tmp_path / name
    path.write_bytes(content)
    with pytest.raises(MeshError):
        load_mesh(path)


def test_nan_is_rejected(tmp_path):
    mesh = sphere()
    vertices = mesh.vertices.copy()
    vertices[0, 0] = np.nan
    bad = trimesh.Trimesh(vertices, mesh.faces, process=False)
    with pytest.raises(MeshError):
        export_glb(bad, tmp_path / "nan.glb")


def test_cli_reports_missing_file(capsys):
    assert main(["check", "nothing.glb"]) == 1
    assert "FAIL" in capsys.readouterr().err
