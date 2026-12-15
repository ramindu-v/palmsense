"""Smoke tests for the PalmSense engine. Run from the project root with:  python -m pytest -q

Only synthetic (drawn) images from this repository are used. A temporary database and a temporary
encryption key are used, so nothing in data/ is touched.
"""
import sys
from pathlib import Path

import numpy as np
import pytest
from cryptography.fernet import Fernet

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from palmsense import config, storage  # noqa: E402
from palmsense.evaluation import rates  # noqa: E402
from palmsense.matching import build_template, compare, decide  # noqa: E402
from palmsense.pipeline import analyze_palm  # noqa: E402

SETTINGS = config.load_settings()
SYN = ROOT / "dataset_synthetic"
DEMO = ROOT / "demo_images"


def _analyze(path, hand="right"):
    return analyze_palm(Path(path).read_bytes(), hand, SETTINGS)


@pytest.fixture()
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DATA_DIR", tmp_path)
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "test.db")
    monkeypatch.setattr(config, "TEMPLATE_KEY", Fernet.generate_key().decode())
    monkeypatch.setattr(config, "ADMIN_PASSWORD", "")
    monkeypatch.setattr(config, "ADMIN_PIN", "")
    return tmp_path


def test_settings_have_threshold_for_active_method():
    m = SETTINGS["matching"]
    assert 0.0 < m["thresholds"][m["decision_method"]] < 1.0


def test_ui_threshold_follows_settings():
    from palmsense.ui import active_threshold
    m = SETTINGS["matching"]
    assert active_threshold() == pytest.approx(m["thresholds"][m["decision_method"]])


def test_demo_palms_pass_and_invalid_images_are_rejected():
    assert _analyze(DEMO / "right_palm.jpg").ok
    assert _analyze(DEMO / "left_palm.jpg", "left").ok
    for name in ("invalid_blurry.jpg", "invalid_dark.jpg", "invalid_no_hand.jpg"):
        assert not _analyze(DEMO / name).ok, name


def test_genuine_probe_accepted_and_impostor_rejected():
    m = SETTINGS["matching"]
    enrol = [_analyze(SYN / "P01" / f"{i}.jpg").vectors for i in (1, 2, 3)]
    template = build_template(enrol)
    genuine = compare(_analyze(SYN / "P01" / "4.jpg").vectors, template, m)
    impostor = compare(_analyze(SYN / "P02" / "4.jpg").vectors, template, m)
    assert decide(genuine, m)[0] is True
    assert decide(impostor, m)[0] is False


def test_rates_handles_perfect_separation():
    trials = [{"genuine": True, "lines": 0.9, "lbp": 0.9, "fusion": 0.9},
              {"genuine": False, "lines": 0.1, "lbp": 0.1, "fusion": 0.1}]
    r = rates(trials, "fusion", 0.5)
    assert r["FAR"] == 0.0 and r["FRR"] == 0.0 and r["accuracy"] == 1.0


def test_password_hashing_round_trip():
    h = storage.hash_password("correct horse battery")
    assert storage.verify_password("correct horse battery", h)
    assert not storage.verify_password("wrong", h)
    assert not storage.verify_password("", h)


def test_templates_are_encrypted_at_rest(temp_db):
    template = build_template([_analyze(SYN / "P01" / f"{i}.jpg").vectors for i in (1, 2, 3)])
    storage.save_enrollment("T01", "right", "left", 3, template, password="a-long-password")
    raw = storage.connect().execute("SELECT data FROM templates WHERE user_id='T01'").fetchall()
    assert raw, "no template rows"
    plain = {np.asarray(v, np.float32).tobytes() for v in template.values()}
    assert all(bytes(r[0]) not in plain for r in raw)
    loaded = storage.load_template("T01")
    assert np.allclose(loaded["lbp"], template["lbp"])
    assert storage.authenticate_password("T01", "a-long-password")[0]
    assert not storage.authenticate_password("T01", "nope")[0]


def test_no_admin_account_without_configured_password(temp_db):
    assert not any(u.get("role") == "admin" for u in storage.list_users())


def test_admin_account_created_only_from_configured_password(temp_db, monkeypatch):
    monkeypatch.setattr(config, "ADMIN_PASSWORD", "a-strong-admin-pass")
    assert storage.get_user("admin")["role"] == "admin"
    assert storage.authenticate_password("admin", "a-strong-admin-pass")[0]
    assert not storage.authenticate_password("admin", "admin")[0]
