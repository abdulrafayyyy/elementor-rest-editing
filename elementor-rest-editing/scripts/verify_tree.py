"""Offline conservative Elementor document diff; never contacts a site."""
import argparse
import json
from pathlib import Path

def read_tree(path):
    obj = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if isinstance(obj, dict) and "meta" in obj:
        obj = json.loads(obj["meta"]["_elementor_data"])
    if not isinstance(obj, list):
        raise ValueError("Expected Elementor node array or REST edit-context object")
    return obj

def index(tree):
    nodes = {}
    def visit(children, parent):
        if not isinstance(children, list):
            raise ValueError("elements must be an array")
        for n in children:
            if not isinstance(n, dict) or not isinstance(n.get("id"), str):
                raise ValueError("Missing node id")
            nid = n["id"]
            if nid in nodes:
                raise ValueError("Duplicate node id: " + nid)
            element_children = n.get("elements", [])
            fields = {k:v for k,v in n.items() if k != "elements"}
            nodes[nid] = (parent, fields, [c.get("id") for c in element_children])
            visit(element_children, nid)
    visit(tree, None)
    return nodes

def exact(a,b):
    if type(a) is not type(b): return False
    if isinstance(a, dict): return a.keys()==b.keys() and all(exact(a[k],b[k]) for k in a)
    if isinstance(a, list): return len(a)==len(b) and all(exact(x,y) for x,y in zip(a,b))
    return a==b

def compare(before, after, allow):
    a,b=index(before),index(after)
    report={"added":sorted(b.keys()-a.keys()),"removed":sorted(a.keys()-b.keys()),
            "changed":sorted(k for k in a.keys()&b.keys() if not exact(list(a[k]),list(b[k])))}
    # Top-level reorder has no parent node to carry that change.
    if [n["id"] for n in before] != [n["id"] for n in after]:
        report["root_order_changed"]=["@root"]
    affected=set().union(*(set(v) for v in report.values()))
    report["unexpected"]=sorted(affected-set(allow))
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("before");p.add_argument("after")
    p.add_argument("--allow",nargs="*",default=[],help="Explicit expected changed/added/removed IDs; @root for root order")
    args=p.parse_args()
    try:
        report=compare(read_tree(args.before),read_tree(args.after),args.allow)
        print(json.dumps(report,indent=2))
        return int(bool(report["unexpected"]))
    except (ValueError, KeyError, TypeError) as exc:
        print("Invalid document:",exc)
        return 2
if __name__=="__main__":
    raise SystemExit(main())
