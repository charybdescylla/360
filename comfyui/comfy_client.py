#!/usr/bin/env python3
"""Client HTTP (stdlib) pour le ComfyUI distant exposé sur le port 8189.

Par défaut : http://127.0.0.1:8189  — c'est le tunnel SSH/PuTTY vers le
ComfyUI de la machine « DeepLearning1 » (GPU1 : Ideogram 4.6, SeedVR2, ESRGAN).
Sur le poste de travail, le port 8188 est le ComfyUI LOCAL (autre machine) :
ne pas confondre — vérifier avec `--check` (argv du serveur = port 8188 interne,
comfyui_version 0.48.0, Quadro RTX 8000, linux).

Usage :
    ./comfy_client.py --check
    ./comfy_client.py --ping                                            # /system_stats
    ./comfy_client.py --upload photo.png=cifor/source.png                # -> input/
    ./comfy_client.py workflows/ideogram46_t2i.json \\
        --set 4.prompt="affiche sobre ..." --set 9.noise_seed=42 \\
        --out /tmp/poster.png
    ./comfy_client.py workflows/ideogram46_blocs.json \\
        --set-file 4.bboxes=ma_composition_bboxes.json \\
        --out /tmp/affiche.png
    ./comfy_client.py workflows/ideogram46_edit.json \\
        --set 5.image=cifor/source.png --set 7.value="Add the woman from ..." \\
        --set 8.value=true --out /tmp/edit.png

    # surcharge d'un champ : NŒUD.CHAMP=VALEUR (typée d'après la valeur actuelle)
    # --set-file NŒUD.CHAMP=CHEMIN  : le contenu du fichier devient la valeur (str)
    # --out FICHIER                  : télécharge l'image ; écrit FICHIER.manifest.json
    # --url URL / env COMFYUI_URL    : cible le serveur (défaut http://127.0.0.1:8189)

Aucune dépendance hors stdlib.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_URL = os.environ.get("COMFYUI_URL", "http://127.0.0.1:8189")


def _url(server: str, path: str) -> str:
    return server.rstrip("/") + path


def _get(server: str, path: str):
    with urllib.request.urlopen(_url(server, path), timeout=60) as r:
        return json.load(r)


def _post_json(server: str, path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        _url(server, path),
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def _upload(server: str, local: Path, target: str) -> dict:
    """POST /upload/image (multipart). target = 'nom.png' ou 'sousdossier/nom.png'."""
    subfolder, _, name = target.rpartition("/")
    boundary = "----comfyclient" + str(int(time.time() * 1000))
    ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    parts: list[bytes] = []

    def field(k: str, v: str) -> None:
        parts.append(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()
        )

    parts.append(
        (
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; "
            f"filename=\"{name}\"\r\nContent-Type: {ctype}\r\n\r\n"
        ).encode()
    )
    parts.append(local.read_bytes())
    parts.append(b"\r\n")
    field("type", "input")
    field("subfolder", subfolder)
    field("overwrite", "true")
    parts.append(f"--{boundary}--\r\n".encode())

    req = urllib.request.Request(
        _url(server, "/upload/image"),
        data=b"".join(parts),
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def apply_override(graph: dict, spec: str) -> None:
    key, sep, value = spec.partition("=")
    if not sep:
        raise SystemExit(f"surcharge mal formée : {spec!r} (attendu NŒUD.CHAMP=VALEUR)")
    node, _, field = key.partition(".")
    if node not in graph or field not in graph[node]["inputs"]:
        raise SystemExit(f"surcharge inconnue : {key}")
    current = graph[node]["inputs"][field]
    if isinstance(current, bool):
        graph[node]["inputs"][field] = value.lower() in ("1", "true", "oui", "yes")
    elif isinstance(current, int) and value.lstrip("-").isdigit():
        graph[node]["inputs"][field] = int(value)
    elif isinstance(current, float):
        graph[node]["inputs"][field] = float(value)
    else:
        graph[node]["inputs"][field] = value


def apply_file_override(graph: dict, spec: str) -> None:
    key, sep, path = spec.partition("=")
    if not sep:
        raise SystemExit(f"surcharge mal formée : {spec!r} (attendu NŒUD.CHAMP=CHEMIN)")
    node, _, field = key.partition(".")
    if node not in graph or field not in graph[node]["inputs"]:
        raise SystemExit(f"surcharge inconnue : {key}")
    graph[node]["inputs"][field] = Path(path).read_text(encoding="utf-8").strip()


def cmd_check(server: str) -> int:
    stats = _get(server, "/system_stats")
    sysinfo = stats.get("system", {})
    print(f"serveur       : {server}")
    print(f"comfyui       : {sysinfo.get('comfyui_version')}")
    print(f"python/torch  : {sysinfo.get('python_version', '').split()[0]} / {sysinfo.get('pytorch_version')}")
    print(f"argv          : {' '.join(sysinfo.get('argv', []))}")
    for d in stats.get("devices", []):
        free = d.get("vram_free", 0) / 2**30
        tot = d.get("vram_total", 0) / 2**30
        print(f"gpu           : {d.get('name')} — {free:.1f}/{tot:.1f} GiB libres")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template", nargs="?", help="graphe JSON au format API (ex. workflows/ideogram46_t2i.json)")
    ap.add_argument("--url", default=DEFAULT_URL, help="URL du serveur ComfyUI (défaut %(default)s)")
    ap.add_argument("--check", action="store_true", help="identité du serveur (system_stats)")
    ap.add_argument("--ping", action="store_true", help="/system_stats brut")
    ap.add_argument("--upload", action="append", default=[], metavar="FICHIER[=SOUSDOSSIER/NOM]")
    ap.add_argument("--set", action="append", default=[], metavar="NŒUD.CHAMP=VALEUR")
    ap.add_argument("--set-file", action="append", default=[], metavar="NŒUD.CHAMP=CHEMIN")
    ap.add_argument("--out", help="copier la (dernière) image produite vers ce chemin")
    ap.add_argument("--timeout", type=int, default=1800, help="attente max en secondes (défaut 1800)")
    args = ap.parse_args()

    try:
        if args.ping:
            print(json.dumps(_get(args.url, "/system_stats"), ensure_ascii=False, indent=2))
            return 0
        if args.check and not args.template:
            return cmd_check(args.url)

        if not args.template:
            ap.error("template requis (ou --check / --ping)")

        for spec in args.upload:
            local_s, sep, target = spec.partition("=")
            local = Path(local_s)
            if not sep:
                target = local.name
            res = _upload(args.url, local, target)
            print(f"upload {local} -> input/{res.get('subfolder', '')}/{res.get('name')}", flush=True)

        graph = json.loads(Path(args.template).read_text(encoding="utf-8"))
        for spec in args.set:
            apply_override(graph, spec)
        for spec in args.set_file:
            apply_file_override(graph, spec)

        t0 = time.time()
        try:
            res = _post_json(args.url, "/prompt", {"prompt": graph})
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            print(f"refusé par ComfyUI ({e.code}) : {body[:2000]}", file=sys.stderr)
            return 1
        pid = res["prompt_id"]
        print(f"prompt_id {pid}", flush=True)

        while time.time() - t0 < args.timeout:
            hist = _get(args.url, f"/history/{pid}")
            if pid in hist:
                entry = hist[pid]
                status = entry.get("status", {})
                if status.get("status_str") == "error":
                    for m in status.get("messages", []):
                        if m[0] == "execution_error":
                            print(json.dumps(m[1], ensure_ascii=False)[:2000], file=sys.stderr)
                    return 1
                files = []
                for node_out in entry.get("outputs", {}).values():
                    for img in node_out.get("images", []):
                        files.append((img.get("subfolder", ""), img["filename"]))
                elapsed = time.time() - t0
                print(f"terminé en {elapsed:.1f}s — {len(files)} image(s)")
                for sub, name in files:
                    q = urllib.parse.urlencode({"filename": name, "subfolder": sub, "type": "output"})
                    url = _url(args.url, f"/view?{q}")
                    print(" ", url)
                    if args.out and name == files[-1][1]:
                        out = Path(args.out)
                        out.parent.mkdir(parents=True, exist_ok=True)
                        with urllib.request.urlopen(url, timeout=300) as r:
                            out.write_bytes(r.read())
                        manifest = {
                            "serveur": args.url,
                            "prompt_id": pid,
                            "template": args.template,
                            "elapsed_s": round(elapsed, 1),
                            "overrides": {"set": args.set, "set_file": args.set_file},
                            "sortie": str(out),
                            "fichier_serveur": f"{sub}/{name}".lstrip("/"),
                            "graph": graph,
                        }
                        Path(str(out) + ".manifest.json").write_text(
                            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
                        )
                        print("  ->", out, "(+ manifest)")
                return 0
            time.sleep(2)
        print("délai dépassé — le job est peut-être toujours en file (/queue)", file=sys.stderr)
        return 1
    except urllib.error.URLError as e:
        print(
            f"serveur injoignable : {args.url} ({e.reason}). "
            "Le tunnel SSH/PuTTY 8189 -> 127.0.0.1:8188 est-il ouvert ?",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
