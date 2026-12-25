#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib deterministic creative, video, news & ideation CLI.

Operations:
- kenburns: compiles zero-jitter supersampled FFmpeg zoompan commands (9x16, 16x9, 1x1)
- news_search: queries live zero-key Hacker News Algolia + Google News RSS
- ideate: builds a deterministic 5W1H x Perspective-Prism angle matrix (zero LLM required)
- consent_intake: emits a strict consent-first opt-in community question & webhook schema
- image_bg_pipeline: compiles a reproducible FLUX/SDXL/ComfyUI -> rembg/BiRefNet -> Ken Burns spec
"""
import argparse
import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "creative_pipeline_grid.json"


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["aspect_presets"] = dict(raw["aspect_presets"])
    resolved["motion_presets"] = dict(raw["motion_presets"])
    resolved["five_w_one_h"] = list(raw["five_w_one_h"])
    resolved["perspective_lenses"] = list(raw["perspective_lenses"])
    resolved["endpoints"] = dict(raw["endpoints"])
    resolved["user_agent"] = str(raw["user_agent"])
    return resolved


def clamp_axis(grid: dict, axis_name: str, value: int) -> int:
    spec = grid["axes"][axis_name]
    low = int(spec["low"])
    high = int(spec["high"])
    if value < low:
        return low
    if value > high:
        return high
    return value


def build_kenburns_plan(
    grid: dict,
    image_path: str,
    output_path: str,
    aspect: str,
    motion: str,
    duration_seconds: int,
    fps: int,
) -> dict:
    dur = clamp_axis(grid, "default_duration_seconds", duration_seconds)
    rate = clamp_axis(grid, "default_fps", fps)
    frames = dur * rate
    dims = grid["aspect_presets"][aspect]
    w = int(dims["width"])
    h = int(dims["height"])
    ss = int(grid["supersample_scale"])
    up_w = w * ss
    preset = grid["motion_presets"][motion]
    z_expr = preset["zoom_expr"].format(frames=frames)
    x_expr = preset["x_expr"].format(frames=frames)
    y_expr = preset["y_expr"].format(frames=frames)
    vf = (
        f"scale={up_w}:-1:flags=lanczos,"
        f"zoompan=z='{z_expr}':x='{x_expr}':y='{y_expr}':d={frames}:s={w}x{h}:fps={rate},"
        f"format=yuv420p"
    )
    cmd = [
        "ffmpeg", "-y", "-loop", "1", "-i", image_path,
        "-vf", vf, "-t", str(dur), "-c:v", "libx264", "-pix_fmt", "yuv420p", output_path,
    ]
    return {
        "op": "kenburns",
        "aspect": aspect,
        "motion": motion,
        "width": w,
        "height": h,
        "fps": rate,
        "duration_seconds": dur,
        "total_frames": frames,
        "filtergraph": vf,
        "ffmpeg_command": " ".join(cmd),
    }


def build_ideation_matrix(grid: dict, topic: str) -> dict:
    angles = []
    for lens in grid["perspective_lenses"]:
        for dim in grid["five_w_one_h"]:
            angles.append({
                "lens": lens,
                "dimension": dim,
                "hook_prompt": f"[{lens}] ({dim.upper()}) Concrete, verifiable angle on {topic}",
            })
    return {
        "op": "ideate",
        "topic": topic,
        "total_angles": len(angles),
        "angles": angles,
    }


def build_consent_intake_schema(topic: str, webhook_target: str) -> dict:
    return {
        "op": "consent_intake",
        "topic": topic,
        "privacy_policy": "explicit_opt_in_only_zero_unauthorized_scraping",
        "membership_questions": [
            {"slot": "q1_role", "prompt": f"What is your primary role or goal related to {topic}?", "required": True},
            {"slot": "q2_rules", "prompt": "Do you agree to group rules (no spam, respect member privacy)?", "required": True},
            {
                "slot": "q3_optional_optin",
                "prompt": f"Optional: Enter your email and type YES to receive our free {topic} checklist and updates (unsubscribe anytime).",
                "required": False,
                "requires_explicit_yes": True,
                "double_opt_in_required": True,
            },
        ],
        "recommended_zero_ban_flow": {
            "pinned_welcome_post_form_webhook": webhook_target,
            "destination_systems": ["leadova", "listmonk", "mautic", "n8n"],
            "forbidden_practices": [
                "storing_unconsented_member_emails_or_profiles",
                "publishing_member_pii_to_shared_knowledge_graphs",
                "automated_browser_credential_or_captcha_bypass",
            ],
        },
    }


def build_image_bg_pipeline_spec(prompt: str, aspect: str, motion: str, grid: dict) -> dict:
    kb = build_kenburns_plan(
        grid, "foreground_composited.png", "final_reel.mp4", aspect, motion,
        grid["default_duration_seconds"], grid["default_fps"],
    )
    return {
        "op": "image_bg_pipeline",
        "prompt": prompt,
        "stage_1_image_gen": {
            "cloud_api_options": ["Tensor.Art TAMS API (owner key)", "AI Horde (free decentralized)", "Hugging Face Inference (FLUX.1-schnell)"],
            "local_open_weight_options": ["Comfy-Org/ComfyUI", "lllyasviel/stable-diffusion-webui-forge", "black-forest-labs/flux"],
            "aspect": aspect,
        },
        "stage_2_background_and_cleanup": {
            "cutout_engines": ["danielgatis/rembg", "ZhengPeng7/BiRefNet"],
            "inpaint_and_upscale": ["Sanster/IOPaint", "upscayl/upscayl"],
            "cc0_background_sources": ["Poly Haven API", "Wikimedia Commons API", "NASA Image Library API", "Internet Archive Public Domain"],
        },
        "stage_3_deterministic_video": kb,
    }


def fetch_live_news(grid: dict, query: str, limit: int) -> dict:
    cap = clamp_axis(grid, "max_news_items", limit)
    q_enc = urllib.parse.quote(query)
    headers = {"User-Agent": grid["user_agent"]}
    hn_items = []
    hn_url = grid["endpoints"]["hn_news"].format(query=q_enc, limit=cap)
    req = urllib.request.Request(hn_url, headers=headers)
    with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
        data = json.loads(resp.read(grid["max_response_bytes"]).decode("utf-8", errors="replace"))
        for hit in (data.get("hits") or [])[:cap]:
            hn_items.append({
                "source": "hacker_news_algolia",
                "title": hit.get("title") or "",
                "url": hit.get("url") or f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                "created_at": (hit.get("created_at") or "")[:grid["date_prefix_len"]],
            })

    gnews_items = []
    gn_url = grid["endpoints"]["google_news_rss"].format(query=q_enc)
    req2 = urllib.request.Request(gn_url, headers=headers)
    with urllib.request.urlopen(req2, timeout=grid["request_timeout_seconds"]) as resp2:
        xml_raw = resp2.read(grid["max_response_bytes"])
        root = ET.fromstring(xml_raw)
        for item in root.findall(".//item")[:cap]:
            gnews_items.append({
                "source": "google_news_rss",
                "title": (item.findtext("title") or "").strip(),
                "url": (item.findtext("link") or "").strip(),
                "pub_date": (item.findtext("pubDate") or "").strip(),
            })

    return {
        "op": "news_search",
        "query": query,
        "hn_count": len(hn_items),
        "google_news_count": len(gnews_items),
        "items": hn_items + gnews_items,
    }


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Grid-governed deterministic creative, Ken Burns, ideation & live news CLI.")
    parser.add_argument("--op", choices=["kenburns", "news_search", "ideate", "consent_intake", "image_bg_pipeline"], required=True)
    parser.add_argument("--topic", type=str, default="small business AI automation")
    parser.add_argument("--query", type=str, default="ffmpeg video automation")
    parser.add_argument("--image", type=str, default="still.png")
    parser.add_argument("--output", type=str, default="out_kenburns.mp4")
    parser.add_argument("--aspect", choices=sorted(grid["aspect_presets"].keys()), default="9x16")
    parser.add_argument("--motion", choices=sorted(grid["motion_presets"].keys()), default="zoom_in")
    parser.add_argument("--duration", type=int, default=grid["default_duration_seconds"])
    parser.add_argument("--fps", type=int, default=grid["default_fps"])
    parser.add_argument("--limit", type=int, default=grid["max_news_items"])
    parser.add_argument("--webhook", type=str, default="https://your-domain.example/api/v1/opt-in")
    args = parser.parse_args(argv)

    if args.op == "kenburns":
        out = build_kenburns_plan(grid, args.image, args.output, args.aspect, args.motion, args.duration, args.fps)
    elif args.op == "news_search":
        out = fetch_live_news(grid, args.query, args.limit)
    elif args.op == "ideate":
        out = build_ideation_matrix(grid, args.topic)
    elif args.op == "consent_intake":
        out = build_consent_intake_schema(args.topic, args.webhook)
    else:
        out = build_image_bg_pipeline_spec(args.topic, args.aspect, args.motion, grid)

    print(json.dumps(out, indent=grid["json_indent"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
