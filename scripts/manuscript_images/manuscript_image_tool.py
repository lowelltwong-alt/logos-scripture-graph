#!/usr/bin/env python3
"""Discover and fetch licensed manuscript photos for the manuscript image registry (T940).

Subcommands
-----------
discover  Read discovery targets and print what each institution publishes:
          IIIF manifest label, licence / rights / attribution text, and canvases
          (label, image service, size), or for HTML pages the IIIF and licence
          links found on the page. Writes a JSON report. Never downloads images.
fetch     For registry rows whose tier is ``open`` or ``noncommercial`` and whose
          ``local_path`` file is missing, download the declared ``fetch_url``,
          verify it is an image, write it, and record bytes and SHA-256 in the
          row. Rows in ``link_only`` are never fetched.

Network is only used here, never in validators or tests. This tool runs in
GitHub Actions because the agent container cannot reach the image hosts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data" / "candidate" / "manuscript_images"
TIERS = ("open", "noncommercial")
UA = "logos-scripture-graph-manuscript-image-registry/1.0 (+https://github.com/lowelltwong-alt/logos-scripture-graph)"
LICENCE_RE = re.compile(r"(creativecommons\.org/[^\"'\s<>]+|rightsstatements\.org/[^\"'\s<>]+)", re.I)
IIIF_RE = re.compile(r"https?://[^\"'\s<>]*(?:manifest(?:\.json)?|/iiif/[^\"'\s<>]*)", re.I)


def get(url: str, accept: str = "*/*", tries: int = 2, timeout: int = 180) -> tuple[int, str, bytes]:
    last = None
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.headers.get("Content-Type", ""), resp.read()
        except urllib.error.HTTPError as exc:
            return exc.code, exc.headers.get("Content-Type", "") if exc.headers else "", b""
        except Exception as exc:  # network flake
            last = exc
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"{url}: {last}")


def _text(value) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " | ".join(_text(v) for v in value)
    if isinstance(value, dict):
        if "@value" in value:
            return _text(value["@value"])
        if "label" in value and "value" in value:
            return f"{_text(value['label'])}: {_text(value['value'])}"
        return " | ".join(_text(v) for v in value.values())
    return str(value)


def summarize_manifest(doc: dict, max_canvases: int) -> dict:
    canvases = []
    raw = (doc.get("sequences") or [{}])[0].get("canvases") or doc.get("items") or []
    for idx, c in enumerate(raw):
        service = width = height = None
        if c.get("images"):
            res = c["images"][0].get("resource", {})
            svc = res.get("service") or {}
            if isinstance(svc, list):
                svc = svc[0] if svc else {}
            service = svc.get("@id") or svc.get("id") or res.get("@id")
        elif c.get("items"):
            try:
                body = c["items"][0]["items"][0]["body"]
                svc = body.get("service") or [{}]
                svc = svc[0] if isinstance(svc, list) else svc
                service = svc.get("@id") or svc.get("id") or body.get("id")
            except (KeyError, IndexError, TypeError):
                pass
        width, height = c.get("width"), c.get("height")
        canvases.append({"index": idx, "id": c.get("@id") or c.get("id"), "label": _text(c.get("label")),
                         "service": service, "width": width, "height": height})
    ranges = [{"label": _text(r.get("label")), "first_canvas": (r.get("canvases") or [None])[0]}
              for r in (doc.get("structures") or [])[:200]]
    meta = [{"label": _text(m.get("label")), "value": _text(m.get("value"))[:400]} for m in (doc.get("metadata") or [])]
    return {
        "kind": "iiif_manifest",
        "label": _text(doc.get("label")),
        "license": _text(doc.get("license") or doc.get("rights")),
        "attribution": _text(doc.get("attribution") or doc.get("requiredStatement"))[:1500],
        "metadata": meta,
        "canvas_count": len(canvases),
        "canvases": canvases if len(canvases) <= max_canvases else canvases[:max_canvases],
        "ranges": ranges,
    }


def discover(args) -> int:
    targets = yaml.safe_load((BASE / "discovery_targets.yaml").read_text(encoding="utf-8"))["targets"]
    report = []
    for t in targets:
        entry = {"target_id": t["target_id"], "url": t["url"]}
        try:
            status, ctype, body = get(t["url"], accept="application/ld+json, application/json, text/html, */*")
            entry.update({"http_status": status, "content_type": ctype, "bytes": len(body)})
            if status == 200 and body:
                text = body.decode("utf-8", "replace")
                doc = None
                if "json" in ctype or text.lstrip().startswith("{"):
                    try:
                        doc = json.loads(text)
                    except json.JSONDecodeError:
                        doc = None
                if isinstance(doc, dict) and ("sequences" in doc or "items" in doc):
                    entry.update(summarize_manifest(doc, args.max_canvases))
                elif "image" in ctype:
                    entry.update({"kind": "image", "sha256": hashlib.sha256(body).hexdigest()})
                else:
                    entry.update({
                        "kind": "html_or_other",
                        "title": (re.search(r"<title>(.*?)</title>", text, re.S | re.I) or [None, ""])[1].strip()[:200],
                        "licence_links": sorted(set(LICENCE_RE.findall(text)))[:20],
                        "iiif_links": sorted(set(IIIF_RE.findall(text)))[:40],
                        "filtered_links": sorted({h for h in re.findall(r'href="([^"]+)"', text)
                                                  if any(k.lower() in h.lower() for k in t.get("link_filter", []))})[:60],
                        "rights_snippets": [m.strip()[:300] for m in re.findall(
                            r"[^<>]{0,160}(?:licen[cs]e|copyright|public domain|rights|Nutzung|Lizenz)[^<>]{0,160}",
                            text, re.I)][:12],
                    })
        except Exception as exc:
            entry["error"] = str(exc)
        report.append(entry)
        print("DISCOVERY " + json.dumps(entry, ensure_ascii=False), flush=True)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


def fetch(args) -> int:
    failures = 0
    for tier in TIERS:
        reg = BASE / tier / "registry.jsonl"
        if not reg.exists():
            continue
        rows = [json.loads(l) for l in reg.read_text(encoding="utf-8").splitlines() if l.strip()]
        changed = False
        for row in rows:
            asset = row.get("asset") or {}
            local = asset.get("local_path")
            if not local or not asset.get("fetch_url") or (BASE / tier / local).exists():
                continue
            path = BASE / tier / local
            url = asset["fetch_url"]
            try:
                status, ctype, body = get(url, accept="image/jpeg, image/*")
            except Exception as exc:
                print(f"FAIL {row['image_id']}: {exc}")
                failures += 1
                continue
            if status != 200 or not body or not (body[:3] == b"\xff\xd8\xff" or body[:8] == b"\x89PNG\r\n\x1a\n"):
                print(f"FAIL {row['image_id']}: HTTP {status} {ctype} {len(body)} bytes")
                failures += 1
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
            asset.update({"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(),
                          "media_type": "image/png" if body[:4] == b"\x89PNG" else "image/jpeg",
                          "fetched_at": time.strftime("%Y-%m-%d", time.gmtime())})
            row["asset"] = asset
            changed = True
            print(f"OK   {row['image_id']}: {len(body)} bytes")
            time.sleep(1)
        if changed:
            reg.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return 1 if failures and args.strict else 0


def _gallery_section(rows: list[dict], tier: str) -> list[str]:
    out = []
    for r in rows:
        w, img, rt, a = r["witness"], r["image"], r["rights"], r["asset"]
        out.append(f"### {w['common_name']}")
        out.append("")
        if a.get("local_path") and a.get("sha256"):
            out.append(f"<img src=\"{a['local_path']}\" alt=\"{img['caption']}\" width=\"320\">")
            out.append("")
        out.append(f"- **What it shows:** {img['caption']}")
        out.append(f"- **Held by:** {w['holding_institution']}, {w['shelfmark']} ({', '.join(w['sigla'])}; {w['date_catalog']})")
        out.append(f"- **Source:** [{r['source']['object_record_url']}]({r['source']['object_record_url']})"
                   + (f" · [IIIF manifest]({r['source']['iiif_manifest_url']})" if r["source"].get("iiif_manifest_url") else ""))
        out.append(f"- **Licence:** `{rt['licence_id']}` ([terms]({rt['licence_url']})), checked {rt['licence_checked_at']}")
        out.append(f"- **Attribution:** {rt['attribution_text']}")
        if not a.get("local_path"):
            out.append("- **File:** not copied here (link only or not yet fetchable); see `notes` in the registry")
        out.append("")
    return out


def render(args) -> int:
    for tier, title, intro in (
        ("open", "Open manuscript photos",
         "Public domain, No Copyright, No Known Copyright, CC0, CC BY or CC BY-SA. Reuse with the attribution shown."),
        ("noncommercial", "Non-commercial manuscript photos",
         "CC BY-NC family. Non-commercial use only. Read [LICENCE_NOTICE.md](LICENCE_NOTICE.md) before using any file here."),
        ("link_only", "Link-only manuscripts",
         "The holding institution does not allow copies. These rows record locators only."),
    ):
        reg = BASE / tier / "registry.jsonl"
        rows = [json.loads(l) for l in reg.read_text(encoding="utf-8").splitlines() if l.strip()]
        lines = [f"# {title}", "", "<!-- Generated by scripts/manuscript_images/manuscript_image_tool.py render. Do not edit by hand. -->", "",
                 intro, "", f"{len(rows)} records. The full record for each image is in [`registry.jsonl`](registry.jsonl).", ""]
        lines += _gallery_section(rows, tier)
        (BASE / tier / "README.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("discover")
    d.add_argument("--out", default="manuscript_image_discovery.json")
    d.add_argument("--max-canvases", type=int, default=400)
    f = sub.add_parser("fetch")
    f.add_argument("--strict", action="store_true")
    sub.add_parser("render", help="Write README.md gallery pages for each tier from the registries")
    args = p.parse_args(argv)
    return {"discover": discover, "fetch": fetch, "render": render}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
