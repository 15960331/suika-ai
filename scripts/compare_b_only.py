"""Run only side B and pair it with a saved baseline (side A).

Side A is the same policy across variants, so rerunning it for every A/B is pure waste.
Run only B on the same seed sequence and pair it with side A from the `--baseline` JSON.
The statistics stay the same paired test as `compare_policy`, at half the compute.

Pairing itself helps little (measured r=+0.11 to +0.18, an SE gain of 6-10%).
Changing one move makes the board diverge, so even on the same seed A and B are nearly uncorrelated.
Pairing is still kept to match the draw luck of the seed set on both sides.

**A baseline becomes invalid when the policy changes.** A warning is shown when the JSON commit and the current HEAD
differ, so do not ignore it and use it anyway.

Plug the change into `_apply_variant` in `compare_policy.py`. Only side B calls it.

Usage:
  python scripts/compare_policy.py --episodes 50 --out artifacts/base.json
  python scripts/compare_b_only.py --baseline artifacts/base.json --episodes 50
  python scripts/compare_b_only.py --baseline artifacts/base.json --offset 50 --episodes 100
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.compare_policy import METRICS, _apply_variant, _head, _line, _run
from src.util.parallel import resolve_workers


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--episodes", type=int, default=100)
    parser.add_argument(
        "--offset",
        type=int,
        default=0,
        help="number of baseline episodes to skip from the start (rerun the same variant on another seed band)",
    )
    parser.add_argument("--workers", type=int, default=None,
                        help="episode parallelism (logical cores/2 when omitted, 1 for serial)")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument(
        "--resume",
        action="store_true",
        help="keep the episodes already in --out and run only the seeds it is missing.",
    )
    args = parser.parse_args()
    workers = resolve_workers(args.workers)

    data = json.loads(args.baseline.read_text(encoding="utf-8"))
    base_all = data["a"]
    max_steps = data["max_steps"]
    if args.offset + args.episodes > len(base_all):
        raise SystemExit(
            f"the baseline has only {len(base_all)} episodes: "
            "lower --episodes or --offset"
        )
    base = sorted(base_all, key=lambda r: r["seed"])[
        args.offset : args.offset + args.episodes
    ]
    seeds = [int(r["seed"]) for r in base]

    stamp = data.get("baseline_commit")
    if stamp and stamp != _head():
        print(f"  warning: baseline commit {stamp[:8]} differs from the current HEAD", flush=True)

    variant = (_apply_variant.__doc__ or "").strip().splitlines()[:1]

    def save(rows: list[dict[str, float]]) -> None:
        """Write what is finished so far. Called after every episode, so a stopped run keeps its work."""
        if args.out is None:
            return
        args.out.parent.mkdir(parents=True, exist_ok=True)
        # Write then rename: a kill in the middle of a write must not leave half a file where the finished
        # episodes used to be.
        tmp = args.out.with_name(args.out.name + ".tmp")
        payload = {
            "baseline": str(args.baseline),
            "episodes": args.episodes,
            "offset": args.offset,
            "max_steps": max_steps,
            "variant": variant,
            "a": base,
            "b": rows,
        }
        tmp.write_bytes(json.dumps(payload, indent=1).encode("utf-8"))
        tmp.replace(args.out)

    have: list[dict[str, float]] = []
    if args.resume:
        if args.out is None:
            raise SystemExit("--resume needs --out: there is nothing to resume from")
        if args.out.exists():
            saved = json.loads(args.out.read_text(encoding="utf-8"))
            for key, want in (
                ("baseline", str(args.baseline)),
                ("offset", args.offset),
                ("max_steps", max_steps),
                ("variant", variant),
            ):
                if saved.get(key) != want:
                    raise SystemExit(
                        f"--resume: {args.out} has {key}={saved.get(key)!r} but this run has {want!r}"
                    )
            wanted = set(seeds)
            have = [r for r in saved.get("b", []) if int(r["seed"]) in wanted]

    rows = _run(seeds, max_steps, True, workers, label="B (new)", have=have, on_row=save)
    save(rows)
    if args.out is not None:
        print(f"  saved raw data: {args.out}")

    print(f"\nepisodes={args.episodes} max_steps={max_steps} "
          f"workers={args.workers} baseline={args.baseline.name}")
    print(
        f"  A = saved baseline (of {len(base_all)} episodes, "
        f"{args.episodes} starting at episode {args.offset})"
    )
    for key, digits in METRICS:
        print(_line(key, base, rows, digits=digits))
    print("  (* = 95% CI does not cross 0)")

    from src.util.stats import paired_stats

    stats = paired_stats([r["score"] for r in base], [r["score"] for r in rows])
    print(f"\n  score paired difference: {stats.delta:+.1f} "
          f"(SD of the difference={stats.sd_diff:.1f}, SE={stats.se:.1f})")
    wins = sum(1 for x, y in zip(base, rows) if y["score"] > x["score"])
    losses = sum(1 for x, y in zip(base, rows) if y["score"] < x["score"])
    print(f"  seed head-to-head (B's view)  win={wins}  loss={losses}  "
          f"tie={len(base) - wins - losses}")


if __name__ == "__main__":
    main()
