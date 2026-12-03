"""Mutation-driven tests for intake_engine: score_device, _vital, _set, guard, evidenced and rule_patch.
Each case pins the exact output (values, units, scores, tiers, patch contents) so small changes in the logic are caught."""
import copy
import json
from datetime import date
from pathlib import Path

import pytest

from app.modules.booking import intake_engine as e

DATA = json.loads((Path(__file__).parent / "mutation_parth_C_data.json").read_text(encoding="utf-8"))


def same(x):
    return json.loads(json.dumps(x, ensure_ascii=False))


@pytest.mark.parametrize("vital,device,expected", DATA["SD"])
def test_score_device(vital, device, expected):
    assert same(e.score_device(vital, device)) == expected


@pytest.mark.parametrize("fid,value,old,expected", DATA["VI"])
def test_vital(fid, value, old, expected):
    assert same(e._vital(fid, copy.deepcopy(value), copy.deepcopy(old))) == expected


@pytest.mark.parametrize("fid,value,form,ok,state", DATA["SETC"])
def test_set(fid, value, form, ok, state):
    st = {"form": copy.deepcopy(form), "sources": {}}
    assert e._set(st, fid, copy.deepcopy(value)) is ok
    assert same(st) == state


@pytest.mark.parametrize("text,target,max_len,expected", DATA["GS"])
def test_guard(text, target, max_len, expected):
    assert e.guard(text, target=target, max_len=max_len) == expected


MSGS = [{"role": "patient", "text": "I have had a cough for 3 days, my father had chest pain last year."},
        {"role": "assistant", "text": "I have fever too"}, {"role": "patient", "text": "dizzy"}, {"role": "patient", "text": "I ate outside food yesterday. Chest pain now!"}]


@pytest.mark.parametrize("updates,targets,expected", DATA["EV"])
def test_evidenced(updates, targets, expected):
    assert same(e.evidenced(copy.deepcopy(updates), MSGS, targets)) == expected


@pytest.mark.parametrize("text,expected", DATA["RP"])
def test_rule_patch(text, expected):
    patch, now, check = e.rule_patch(text)
    patch = dict(patch)
    if "onset_date" in patch:
        patch["onset_date"] = (date.today() - date.fromisoformat(patch["onset_date"])).days
    assert same([patch, now, check]) == expected
