"""사용법:
  python -m factory check MESH [--glb OUT.glb]
  python -m factory compare REFERENCE PREDICTED
"""
import argparse
import json
import sys

from .analyze import analyze
from .evaluate import evaluate
from .io import MeshError, export_glb, load_mesh


def main(argv=None):
    parser = argparse.ArgumentParser(prog="factory")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check")
    check.add_argument("mesh")
    check.add_argument("--glb")
    compare = sub.add_parser("compare")
    compare.add_argument("reference")
    compare.add_argument("predicted")
    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            mesh = load_mesh(args.mesh)
            result = analyze(mesh)
            if args.glb:
                export_glb(mesh, args.glb)
        else:
            result = evaluate(load_mesh(args.reference), load_mesh(args.predicted))
    except MeshError as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
