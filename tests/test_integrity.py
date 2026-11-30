"""Integrity tests for the ComplyForge dataset and derived statistics.

Run:  pytest -q      (from the repo root)

These guard the single-source-of-truth: if an edit to controls_data.py or risk_data.py
breaks internal consistency, CI fails before any artifact is published.
"""
import pytest

from controls_data import CONTROLS, STATUS_ORDER, RISK_ORDER, IMPL, PART, NOIM, NA
from risk_data import RISKS, band
import compute_stats as S

VALID_STATUS = set(STATUS_ORDER)
VALID_RISK = set(RISK_ORDER) | {"None", "N/A"}
GAP_STATUSES = {PART, NOIM}


# --- controls ---------------------------------------------------------------
def test_exactly_93_controls():
    assert len(CONTROLS) == 93


def test_control_ids_unique():
    ids = [c["id"] for c in CONTROLS]
    assert len(set(ids)) == len(ids)


@pytest.mark.parametrize("c", CONTROLS, ids=[c["id"] for c in CONTROLS])
def test_control_fields_valid(c):
    assert c["status"] in VALID_STATUS, f"{c['id']} bad status {c['status']}"
    assert c["risk"] in VALID_RISK, f"{c['id']} bad risk {c['risk']}"
    assert c["theme"] in {"Organizational", "People", "Physical", "Technological"}
    assert c["nist"].strip(), f"{c['id']} missing NIST crosswalk"
    assert c["owner"].strip() and c["evidence"].strip()


@pytest.mark.parametrize("c", CONTROLS, ids=[c["id"] for c in CONTROLS])
def test_gaps_have_remediation(c):
    """Partial/Not-Implemented controls must carry a real gap, remediation, target, risk."""
    if c["status"] in GAP_STATUSES:
        for f in ("gap", "remediation", "target"):
            assert c[f] and c[f] != "—", f"{c['id']} missing {f}"
        assert c["risk"] in {"Critical", "High", "Medium", "Low"}, \
            f"{c['id']} gap must have a severity"


@pytest.mark.parametrize("c", CONTROLS, ids=[c["id"] for c in CONTROLS])
def test_na_controls_marked(c):
    if c["status"] == NA:
        assert c["risk"] == "N/A"


# --- risks ------------------------------------------------------------------
def test_risk_ids_unique():
    ids = [r["id"] for r in RISKS]
    assert len(set(ids)) == len(ids)


@pytest.mark.parametrize("r", RISKS, ids=[r["id"] for r in RISKS])
def test_risk_scores_in_range(r):
    for k in ("l_inh", "i_inh", "l_res", "i_res"):
        assert 1 <= r[k] <= 5, f"{r['id']} {k} out of range"
    # residual should never exceed inherent
    assert r["l_res"] * r["i_res"] <= r["l_inh"] * r["i_inh"], \
        f"{r['id']} residual > inherent"


@pytest.mark.parametrize("r", RISKS, ids=[r["id"] for r in RISKS])
def test_risk_links_real_controls(r):
    ids = {c["id"] for c in CONTROLS}
    assert r["controls"], f"{r['id']} links no controls"
    for cid in r["controls"]:
        assert cid in ids, f"{r['id']} links unknown control {cid}"


def test_band_boundaries():
    assert band(4) == "Low" and band(5) == "Medium"
    assert band(9) == "Medium" and band(10) == "High"
    assert band(14) == "High" and band(15) == "Critical"


# --- derived statistics -----------------------------------------------------
def test_counts_reconcile():
    counts = S.overall_counts()
    assert sum(counts.values()) == 93
    _, napp = S.compliance_score()
    assert napp == 93 - counts.get(NA, 0)
    assert counts.get(IMPL, 0) + counts.get(PART, 0) + counts.get(NOIM, 0) == napp


def test_weighted_score_bounds():
    score, _ = S.compliance_score()
    assert 0.0 <= score <= 100.0
    # sanity: known posture is in a believable pre-cert band
    assert 70 <= score <= 85


def test_gap_count_matches_severities():
    gaps = S.gaps()
    by_sev = S.gaps_by_severity()
    assert sum(by_sev.values()) == len(gaps)
    assert by_sev.get("Critical", 0) >= 1
