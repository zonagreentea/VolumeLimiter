import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "volume_limiter.py"

spec = importlib.util.spec_from_file_location("volume_limiter", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_clamps_volume_to_limit():
    assert module.clamp_volume(90, 85) == 85
    assert module.clamp_volume(70, 85) == 70


def test_normalizes_limit_to_db_range():
    assert module.normalize_limit(74) == 75
    assert module.normalize_limit(101) == 100
    assert module.normalize_limit(85) == 85


def test_default_limit_is_85_db():
    assert module.DEFAULT_LIMIT_DB == 85
