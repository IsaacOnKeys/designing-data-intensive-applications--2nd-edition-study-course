"""Run one lab or all labs from the course root."""
import argparse
import importlib.util
from pathlib import Path
import traceback
ROOT=Path(__file__).resolve().parent

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run_lab(folder,solution):
    number=folder.name[:2]
    try:
        module=load(folder/("solution.py" if solution else "starter.py"),f"lab_{number}")
        tests=load(folder/"checks.py",f"checks_{number}")
        tests.run(module)
    except NotImplementedError as exc:
        print(f"INCOMPLETE {folder.name}: {exc}")
        return False
    except Exception:
        print(f"FAIL {folder.name}:")
        traceback.print_exc()
        return False
    print(f"PASS {folder.name}")
    return True

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab",help="chapter number 1-14, or all")
    parser.add_argument("--solution",action="store_true",help="test reference solutions")
    args=parser.parse_args()
    folders=sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name[:2].isdigit())
    if args.lab!="all":
        try: number=int(args.lab)
        except ValueError: parser.error("Use 1-14 or all")
        folders=[f for f in folders if int(f.name[:2])==number]
        if not folders: parser.error("Lab must be in 1-14")
    passed=sum(run_lab(f,args.solution) for f in folders)
    print(f"{passed}/{len(folders)} labs passed")
    return 0 if passed==len(folders) else 1

if __name__=="__main__":
    raise SystemExit(main())
