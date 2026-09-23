"""Pit two bootstrap variants against each other and report the difference by phase.

A tool for localizing 'where it got better/worse' after a change.
The same seed sequence is run through both A and B, reporting not just means but per-seed wins and losses,
and metrics split into early and late game.

**Plug the change you want to compare into `_apply_variant`.** Left empty, A and B
are the same policy and a warning that every seed tied appears.

Per metric, the paired t value and 95% CI of the difference on the same seeds are reported (`src/stats.py`).
This prevents reading 'it got better' from a rise or fall in the mean; a row whose CI crosses 0
says nothing at that n. The n@5% column is the number of episodes needed to speak to that metric
at 5% precision; the smaller, the fewer runs needed to read a change.

Omitting --seed starts from a random seed every time. Reusing fixed seeds over and over
makes it easy to misread a collapse that happened by chance on that seed set as 'reproduced'.

Usage:
  python scripts/compare_policy.py
  python scripts/compare_policy.py --episodes 60 --max-steps 300 --workers 8
  python scripts/compare_policy.py --episodes 100 --max-steps 400 --out artifacts/ab.json
"""

from __future__ import annotations

import argparse
import json
import secrets
import subprocess
import sys
import time
from collections.abc import Callable
from concurrent.futures import Executor, ProcessPoolExecutor, as_completed
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts._episodes import play_episode
from src.util.parallel import resolve_workers
from src.util.stats import correlation, paired_stats

# The rows of the A/B table, with the digits each is printed to. compare_b_only prints the same table.
METRICS = (
    ("score", 2),
    ("early_score", 2),
    ("steps", 1),
    ("merges", 1),
    ("cascades", 2),
    ("max_type", 2),
    ("early_crown", 1),
    ("dead", 3),
    ("dead_early", 3),
)


def _head() -> str:
    """The current HEAD. Records which policy a saved side A belongs to."""
    try:
        return subprocess.run(
            ["git", "-C", str(Path(__file__).resolve().parents[1]), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except Exception:
        return ""


def _apply_variant(enabled: bool) -> None:
    """Switch the change to compare here (side B is enabled=True).

    Called in each worker process before running episodes. Leaving toggles for permanent rules
    adds dead branches, so empty the body once the experiment is over.
    Left empty, A and B are the same policy and a warning that every seed tied appears.

    Weights are swapped by rewriting module attributes. Penalty constants are in src.penalties,
    search coarseness and the lookahead discount in src.policy.

    Example:
        from src import penalties
        penalties.BURY_WEIGHT = 30.0 if enabled else 20.0

    To plug in a learned value function, use VALUE_MODEL / VALUE_WEIGHT of `src.policy`.
    The λ scale comes from `scripts/value_escape.py` (the fraction escaping the band).
    """
    # Pending: fold near-identical lookahead boards (NOTES 'Where the frames of a drop go').
    from src import policy

    policy.LOOKAHEAD_FOLD_PX = 1.0 if enabled else 0.0


def _episode(
    seed: int,
    max_steps: int,
    variant: bool,
    pool: Executor | None = None,
) -> dict[str, float]:
    """Run one episode and return metrics. Runs on the ProcessPool worker side.

    pool is passed from _run only when 'there is nothing to parallelize per episode (workers<=1)'.
    The side that spreads episodes themselves over a ProcessPool leaves it None to avoid double parallelism.
    """
    from src.policy import choose_x

    _apply_variant(variant)
    return play_episode(seed, lambda obs: choose_x(obs, pool=pool), max_steps)


def _run(
    seeds: list[int],
    max_steps: int,
    variant: bool,
    workers: int,
    *,
    label: str,
    have: list[dict[str, float]] | None = None,
    on_row: Callable[[list[dict[str, float]]], None] | None = None,
) -> list[dict[str, float]]:
    """Play `seeds` on one side, keeping whatever episodes `have` already holds.

    `on_row` is called with the rows finished so far after every episode, so a killed or crashed run leaves
    its finished episodes behind. Side A of an n=100 comparison is about two hours, and `--out` used to be
    written only once both sides were done, so stopping at episode 99 left nothing at all.
    """
    started = time.monotonic()
    rows = list(have or [])
    done_seeds = {int(r["seed"]) for r in rows}
    todo = [s for s in seeds if s not in done_seeds]
    kept = len(rows)
    if kept:
        print(f"  {label}: {kept} episodes already saved, running {len(todo)}...", flush=True)
    else:
        print(f"  {label}: running {len(todo)} episodes...", flush=True)
    if not todo:
        return sorted(rows, key=lambda r: r["seed"])

    def finished(row: dict[str, float]) -> None:
        rows.append(row)
        if on_row is not None:
            on_row(sorted(rows, key=lambda r: r["seed"]))

    if workers <= 1:
        # With nothing to parallelize per episode, parallelize choose_x candidate evaluation instead.
        with ProcessPoolExecutor() as move_pool:
            for done, s in enumerate(todo, start=1):
                finished(_episode(s, max_steps, variant, pool=move_pool))
                print(
                    f"    {done + kept}/{len(seeds)}  ({time.monotonic() - started:.0f}s)",
                    end="\r",
                    flush=True,
                )
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(_episode, s, max_steps, variant) for s in todo]
            for done, future in enumerate(as_completed(futures), start=1):
                finished(future.result())
                print(
                    f"    {done + kept}/{len(seeds)}  ({time.monotonic() - started:.0f}s)",
                    end="\r",
                    flush=True,
                )
    rows.sort(key=lambda r: r["seed"])
    print(f"  {label}: done {time.monotonic() - started:.0f}s" + " " * 20, flush=True)
    return rows


def _column(rows: list[dict[str, float]], key: str) -> list[float]:
    return [r[key] for r in rows]


def _fmt(value: float, digits: int) -> str:
    return "-" if value != value else f"{value:.{digits}f}"


def _line(
    label: str,
    base: list[dict[str, float]],
    new: list[dict[str, float]],
    *,
    digits: int = 2,
) -> str:
    """The row for one metric. Not just means but the paired t, 95% CI and required n.

    n@5% is 'the number of episodes needed to speak to that metric at 5% precision'. It is relative
    so that metrics are compared on the same yardstick. The smaller it is,
    the fewer episodes needed to read a change = better suited as a proxy.
    r is the correlation of the metric in that row with score, a guide to whether it means anything as a proxy.
    """
    stats = paired_stats(_column(base, label), _column(new, label))
    pct = f"{stats.delta / stats.mean_a * 100:+6.1f}%" if stats.mean_a else "     -"
    ci = (
        f"[{stats.ci_lo:+8.1f},{stats.ci_hi:+8.1f}]"
        if stats.ci_lo == stats.ci_lo
        else " " * 19
    )
    n5 = stats.required_n(abs(stats.mean_a) * 0.05) if stats.mean_a else float("nan")
    r = correlation(
        _column(base, label) + _column(new, label),
        _column(base, "score") + _column(new, "score"),
    )
    mark = " *" if stats.significant else "  "
    return (
        f"  {label:<12}{_fmt(stats.mean_a, digits):>9} ->{_fmt(stats.mean_b, digits):>9}"
        f" ({pct}) t={_fmt(stats.t, 2):>6} {ci}{mark}"
        f" n@5%={_fmt(n5, 0):>7} r={_fmt(r, 2):>5}"
    )


def _resume_rows(
    out: Path | None, seed: int, max_steps: int, variant: str, seeds: list[int]
) -> tuple[list[dict[str, float]], list[dict[str, float]]]:
    """Episodes already in `out`, refused unless they belong to the same experiment.

    Pooling episodes across a code change or a different seed start would silently measure two policies as
    one, the failure mode the `baseline_commit` warning of `compare_b_only.py` exists for.
    """
    if out is None:
        raise SystemExit("--resume needs --out: there is nothing to resume from")
    if not out.exists():
        return [], []
    saved = json.loads(out.read_text(encoding="utf-8"))
    for key, want in (("seed", seed), ("max_steps", max_steps), ("variant", variant)):
        if saved.get(key) != want:
            raise SystemExit(f"--resume: {out} has {key}={saved.get(key)!r} but this run has {want!r}")
    if saved.get("baseline_commit") != _head():
        raise SystemExit(
            f"--resume: {out} was recorded at {saved.get('baseline_commit')} and HEAD is {_head()}."
            " Resuming across a code change pools two policies into one comparison."
        )
    wanted = set(seeds)
    kept = [[r for r in saved.get(side, []) if int(r["seed"]) in wanted] for side in ("a", "b")]
    dropped = len(saved.get("a", [])) + len(saved.get("b", [])) - len(kept[0]) - len(kept[1])
    if dropped:
        print(f"  --resume: ignoring {dropped} saved episodes outside this seed range")
    return kept[0], kept[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=40)
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="random every time when omitted. Avoid reusing fixed seeds.",
    )
    # The old default of 100 was half a natural game (median 210 moves), and all 200 measured runs were truncated.
    # The default measured only the cost of setting up and not the return, so it is 400.
    parser.add_argument("--max-steps", type=int, default=400)
    parser.add_argument("--workers", type=int, default=None,
                        help="episode parallelism (logical cores/2 when omitted, 1 for serial)")
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="save per-seed raw data as JSON (so metrics can be chosen again later).",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="keep the episodes already in --out and run only the seeds it is missing.",
    )
    args = parser.parse_args()
    workers = resolve_workers(args.workers)
    seed = args.seed if args.seed is not None else secrets.randbelow(1_000_000)

    seeds = [seed + i for i in range(args.episodes)]
    # Docstrings are stripped by -OO, so read it assuming it may be absent. Failing here
    # loses hours of finished raw data before it is saved.
    variant_doc = (_apply_variant.__doc__ or "").strip().splitlines()
    variant = variant_doc[0] if variant_doc else ""

    def save(a_rows: list[dict[str, float]], b_rows: list[dict[str, float]]) -> None:
        """Write what is finished so far. Called after every episode, so a stopped run keeps its work."""
        if args.out is None:
            return
        args.out.parent.mkdir(parents=True, exist_ok=True)
        # Write then rename: a kill in the middle of a write must not leave half a file where the finished
        # episodes used to be.
        tmp = args.out.with_name(args.out.name + ".tmp")
        tmp.write_text(
            json.dumps(
                {
                    "seed": seed,
                    # When side A is reused with `compare_b_only.py`, check that the policy has not
                    # changed. A stale baseline takes effect silently.
                    "baseline_commit": _head(),
                    "episodes": args.episodes,
                    "max_steps": args.max_steps,
                    "variant": variant,
                    "a": a_rows,
                    "b": b_rows,
                },
                indent=1,
            ),
            encoding="utf-8",
        )
        tmp.replace(args.out)

    have_a, have_b = (
        _resume_rows(args.out, seed, args.max_steps, variant, seeds)
        if args.resume
        else ([], [])
    )
    base = _run(
        seeds, args.max_steps, False, workers,
        label="A (base)", have=have_a, on_row=lambda rows: save(rows, have_b),
    )
    new = _run(
        seeds, args.max_steps, True, workers,
        label="B (new) ", have=have_b, on_row=lambda rows: save(base, rows),
    )
    save(base, new)
    if args.out is not None:
        print(f"  saved raw data: {args.out}")

    print(
        f"\nepisodes={args.episodes} seed={seed} "
        f"max_steps={args.max_steps} workers={workers}"
    )
    print("  A = _apply_variant(False)   B = _apply_variant(True)")

    # Truncation caps the runs that went long, so the better the change the more it is underestimated.
    # Warning only on 'all truncated' would let partial truncation pass without warning.
    total = len(base) + len(new)
    capped = sum(1 for row in base + new if row["steps"] >= args.max_steps)
    if capped == total:
        print(
            f"\n  ** all {capped} episodes truncated at max_steps={args.max_steps}. **\n"
            "  ** Not one natural end, so neither survival time nor stage reached is measured. **\n"
            "  ** Increase --max-steps and measure again. Do not trust the numbers below. **"
        )
    elif capped:
        print(
            f"\n  ** {capped}/{total} episodes truncated at max_steps={args.max_steps}"
            f" ({capped / total * 100:.0f}%). **\n"
            "  ** The truncated ones are games that went long, so the difference is compressed by that much. **"
        )
    print()
    for key, digits in METRICS:
        print(_line(key, base, new, digits=digits))
    print(
        "  (* = 95% CI does not cross 0 / n@5%: episodes needed to speak to a 5% difference"
        " / r: correlation with score)"
    )

    # The real verdict is the paired score difference. Only here is the conclusion written out.
    score_stats = paired_stats(_column(base, "score"), _column(new, "score"))
    print(
        f"\n  score paired difference: {score_stats.delta:+.1f} "
        f"(SD of the difference={_fmt(score_stats.sd_diff, 1)}, SE={_fmt(score_stats.se, 1)})"
    )
    if score_stats.sd_diff == 0.0:
        print("  score is identical on every pair. No difference, no test needed.")
    elif score_stats.significant:
        print("  95% CI does not cross 0. Significant at this n.")
    else:
        need = score_stats.required_n(100.0)
        print(
            "  95% CI crosses 0 = no significant difference at this n."
            f" Speaking to +/-100 points needs about n={_fmt(need, 0)}."
        )

    # Per-seed head-to-head. Even if the mean does not move, split wins and losses mean something different.
    wins = sum(1 for a, b in zip(base, new) if b["score"] > a["score"])
    losses = sum(1 for a, b in zip(base, new) if b["score"] < a["score"])
    ties = args.episodes - wins - losses
    print(f"\n  seed head-to-head (B's view)  win={wins}  loss={losses}  tie={ties}")
    if ties == args.episodes:
        print("  ** identical on every seed. The change does not fire under these conditions **")

    worst = sorted(zip(base, new), key=lambda p: p[1]["score"] - p[0]["score"])[:5]
    print("\n  seeds that worsened most:")
    for a, b in worst:
        if b["score"] >= a["score"]:
            break
        print(
            f"    seed={int(a['seed']):4d} score {a['score']:7.0f} -> {b['score']:7.0f}"
            f"  steps {a['steps']:3.0f} -> {b['steps']:3.0f}"
            f"  max_type {a['max_type']:.0f} -> {b['max_type']:.0f}"
        )


if __name__ == "__main__":
    main()
