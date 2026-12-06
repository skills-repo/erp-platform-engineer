#!/usr/bin/env python3
"""erp_delivery_gate.py — ERP 交付五件套与三层验证证据门禁。

校验五件套字段存在性与三层验证证据；ready/delivered 态强制真实环境测试证据。
只读 JSON 清单，不连 ERP、不执行割接、不伪造验证结论。

支持 --help / --input / --strict / --json / --selfcheck。
"""
import argparse
import json
import sys

FIVE = ("change_summary", "mapping", "rollback_plan", "known_unknowns", "verifications")
LAYERS = ("structure", "readback", "real_environment")
READY = ("ready", "delivered")


def issues_from(doc):
    issues = []
    for k in FIVE:
        v = doc.get(k)
        if v in (None, "", [], {}):
            issues.append("missing:" + k)

    ver = doc.get("verifications")
    if not isinstance(ver, dict):
        issues.append("verifications_not_object")
        ver = {}
    for layer in LAYERS:
        ev = ver.get(layer)
        if not isinstance(ev, dict) or not ev.get("evidence"):
            issues.append("missing_evidence:" + layer)

    status = (doc.get("status") or "draft")
    if status in READY:
        re = ver.get("real_environment")
        if not isinstance(re, dict):
            issues.append("ready_missing_real_environment")
        else:
            if not (re.get("evidence") or "").strip():
                issues.append("ready_missing_real_evidence")
            env = (re.get("environment") or "").strip()
            if not env:
                issues.append("ready_missing_environment")
        rp = doc.get("rollback_plan")
        if not isinstance(rp, dict) or not (rp.get("steps") or "").strip():
            issues.append("ready_missing_rollback_steps")
    return issues


def selfcheck():
    good = {
        "status": "ready",
        "change_summary": "字段映射调整",
        "mapping": {"source": "odoo", "target": "netsuite"},
        "rollback_plan": {"steps": "restore snapshot"},
        "known_unknowns": "历史数据不含附件",
        "verifications": {
            "structure": {"evidence": "schema diff ok"},
            "readback": {"evidence": "10/10 records match"},
            "real_environment": {"evidence": "path passed", "environment": "staging"},
        },
    }
    assert issues_from(good) == [], issues_from(good)

    bad = {"status": "delivered", "change_summary": "x", "mapping": {"a": 1},
           "known_unknowns": "none", "verifications": {
               "structure": {"evidence": "ok"},
               "real_environment": {"evidence": "", "environment": ""},
           }}
    found = issues_from(bad)
    for expected in ("missing:rollback_plan", "missing_evidence:readback",
                     "ready_missing_real_evidence", "ready_missing_environment",
                     "ready_missing_rollback_steps"):
        assert expected in found, "selfcheck 漏检: " + expected + " => " + repr(found)
    return True


def main():
    ap = argparse.ArgumentParser(description="ERP 交付五件套与三层验证门禁")
    ap.add_argument("--input", help="交付清单 JSON 路径")
    ap.add_argument("--strict", action="store_true", help="有问题退出 1")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    ap.add_argument("--selfcheck", action="store_true", help="内置样本自证门禁有效")
    args = ap.parse_args()

    if args.selfcheck:
        selfcheck()
        out = {"selfcheck": "PASS"}
        print(json.dumps(out, ensure_ascii=False) if args.json else "selfcheck PASS")
        return 0

    if not args.input:
        print("ERROR: 需要 --input 或 --selfcheck", file=sys.stderr)
        return 2
    try:
        with open(args.input, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception as e:
        print("ERROR: 读取输入失败: %s" % e, file=sys.stderr)
        return 2

    issues = issues_from(doc)
    result = {"ok": not issues, "issue_count": len(issues), "issues": issues}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("OK" if not issues else "\n".join("ISSUE " + x for x in issues))
    return 1 if (issues and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
