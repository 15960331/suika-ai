"""weight_escape replays choose_x's two-ply rule from its cache; it has to fold the lookahead the same way."""

from __future__ import annotations

import pytest

from scripts import weight_escape as we
from src import policy as pol
from src.vision.classify import fruit_radius
from src.vision.normalized import NORMALIZED_HEIGHT
from src.vision.state import Fruit


def _board(dx: float = 0.0, grape_x: float = 200.0) -> list[Fruit]:
    return [
        Fruit(type=t, x=x + dx, y=NORMALIZED_HEIGHT - fruit_radius(t), radius=fruit_radius(t), confidence=100.0)
        for x, t in ((60.0, 3), (grape_x, 1), (320.0, 0))
    ]


def _position() -> we.Position:
    boards = [_board(), _board(dx=0.4), _board(grape_x=260.0)]
    shifts = {
        (i, j): s
        for i, a in enumerate(boards)
        for j, b in enumerate(boards)
        if i != j and (s := pol.board_shift(a, b)) is not None and s <= we._SHIFT_KEEP_PX
    }
    # Candidate 1 is a jittered copy of 0 whose own reply happens to be far better.
    return we.Position(
        seed=0, step=0,
        held=[(1.0, {"score": 1.0}, False), (0.95, {"score": 0.95}, False), (0.5, {"score": 0.5}, False)],
        replies=[[(0.0, {})], [(1.0, {})], [(0.0, {})]],
        has_next=True, teacher=-1, fruits=3, crown=0.0, aim=[None, None, None], shifts=shifts,
    )


def test_replay_folds_like_choose_x(monkeypatch: pytest.MonkeyPatch) -> None:
    pos = _position()
    monkeypatch.setattr(pol, "LOOKAHEAD_FOLD_PX", 0.0)
    assert we._choose(pos, "score", 1.0, "both") == 1
    monkeypatch.setattr(pol, "LOOKAHEAD_FOLD_PX", 1.0)
    # The copy takes the reply of the board it folds into, so its jittered reply no longer wins.
    assert we._choose(pos, "score", 1.0, "both") == 0
    boards = [_board(), _board(dx=0.4), _board(grape_x=260.0)]
    heads, head_of = pol._fold_boards(boards)
    assert [we._fold_head(pos, [0, 1, 2], i) for i in range(3)] == [heads[k] for k in head_of]
