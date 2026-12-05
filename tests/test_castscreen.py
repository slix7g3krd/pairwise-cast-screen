import pytest
import mobile.castscreen as mod

CASES = [
    ("csc_native_ratio", (1,)),
    ("csc_audio_route", (1,)),
    ("csc_episode_sync", (1,)),
    ("csc_resume_progress", (1,)),
    ("csc_device_identity", (1,)),
    ("csc_conn_callback", (1,)),
    ("load_castscreen", (1,)),
    ("build_castscreen", (1,)),
    ("render_castscreen", (1,)),
    ("validate_castscreen", (1,)),
    ("metrics_castscreen", (1,)),
    ("audit_castscreen", (1,)),
    ("fallback_castscreen", (1,)),
    ("determinism_castscreen", (1,)),
    ("replay_castscreen", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
