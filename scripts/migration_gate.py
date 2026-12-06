#!/usr/bin/env python3
"""migration_gate.py — ERP 迁移映射与对账工件字段级门禁。

校验：必填字段、跳过理由、源 ID 重复、数量差额可解释、ready/done 态的
验证证据 / 回滚 / 对账。只读 JSON 清单，不连 ERP、不执行迁移。

支持 --help / --input / --strict / --json / --selfcheck。
"""
import argparse
import json
import sys

REQUIRED_TOP = ("source_platform", "target_platform", "mappings", "reconciliation", "cutover")
MAPPING_FIELDS = ("source_id", "target_field", "rule")
SKIP_REASON = "skip_reason"
VALID_STATUS = ("draft", "ready", "done")


def issues_from(doc):
    issues = []
    for k in REQUIRED_TOP:
        if k not in doc or doc.get(k) in (None, "", [], {}):
            issues.append("missing_top:" + k)

    mappings = doc.get("mappings") or []
    if not isinstance(mappings, list):
        issues.append("mappings_not_list")
        mappings = []
    seen = set()
    for i, m in enumerate(mappings):
        if not isinstance(m, dict):
            issues.append("mapping_not_object:%d" % i)
            continue
        src = m.get("source_id")
        skipped = bool((m.get(SKIP_REASON) or "").strip())
        for f in MAPPING_FIELDS:
            if f not in m or m.get(f) in (None, ""):
                # 显式 skip 的字段可不填 target_field / rule，但必须给出 skip_reason
                if f in ("target_field", "rule") and skipped:
                    continue
                issues.append("missing_mapping_field:%d:%s" % (i, f))
        if not m.get("target_field") and not skipped:
            issues.append("missing_skip_reason:%d" % i)
        if src is not None:
            if src in seen:
                issues.append("duplicate_source_id:%s" % src)
            seen.add(src)

    recon = doc.get("reconciliation") or {}
    if isinstance(recon, dict):
        for side in ("source_count", "target_count"):
            if side not in recon:
                issues.append("missing_recon:%s" % side)
        if "source_count" in recon and "target_count" in recon:
            try:
                diff = int(recon["source_count"]) - int(recon["target_count"])
            except (TypeError, ValueError):
                issues.append("recon_not_integer")
                diff = None
            if diff not in (None, 0) and not (recon.get("difference_explanation") or "").strip():
                issues.append("unexplained_difference")
    else:
        issues.append("recon_not_object")

    cutover = doc.get("cutover") or {}
    status = doc.get("status", "draft")
    if status not in VALID_STATUS:
        issues.append("invalid_status")
    if isinstance(cutover, dict) and not (cutover.get("rollback") or "").strip():
        issues.append("missing_rollback")

    if status in ("ready", "done"):
        checks = doc.get("verifications") or {}
        if not isinstance(checks, dict):
            issues.append("verifications_not_object")
        else:
            for layer in ("structure", "readback", "real_environment"):
                ev = checks.get(layer)
                if not isinstance(ev, dict) or not ev.get("evidence"):
                    issues.append("missing_verification:" + layer)
        if not isinstance(cutover, dict) or not (cutover.get("rollback") or "").strip():
            issues.append("ready_missing_rollback")
    return issues


def selfcheck():
    good = {
        "source_platform": "odoo", "target_platform": "netsuite", "status": "ready",
        "mappings": [{"source_id": "x1", "target_field": "entity", "rule": "direct"}],
        "reconciliation": {"source_count": 10, "target_count": 10},
        "cutover": {"rollback": "restore snapshot"},
        "verifications": {
            "structure": {"evidence": "ok"},
            "readback": {"evidence": "ok"},
            "real_environment": {"evidence": "env=prod date=2026-12-06", "environment": "prod"},
        },
    }
    assert issues_from(good) == [], issues_from(good)

    bad = {
        "status": "done",
        "mappings": [
            {"source_id": "x1", "target_field": "", "rule": ""},
            {"source_id": "x1", "target_field": "entity", "rule": "direct"},
        ],
        "reconciliation": {"source_count": 10, "target_count": 8},
        "cutover": {},
    }
    found = issues_from(bad)
    for expected in ("missing_top:source_platform", "missing_top:target_platform",
                     "missing_mapping_field:0:rule", "duplicate_source_id:x1",
                     "unexplained_difference", "missing_rollback", "ready_missing_rollback"):
        assert expected in found, "selfcheck 漏检: " + expected + " => " + repr(found)
    return True


def main():
    ap = argparse.ArgumentParser(description="ERP 迁移映射与对账门禁")
    ap.add_argument("--input", help="迁移清单 JSON 路径")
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
