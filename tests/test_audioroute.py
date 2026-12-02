import pytest
import mobile.audioroute as mod

CASES = [
    ("aur_actual_device", (1,)),
    ("aur_pause_dedupe", (1,)),
    ("aur_resume_breakpoint", (1,)),
    ("aur_user_priority", (1,)),
    ("aur_progress_sync", (1,)),
    ("aur_notify_idempotent", (1,)),
    ("load_audioroute", (1,)),
    ("build_audioroute", (1,)),
    ("render_audioroute", (1,)),
    ("validate_audioroute", (1,)),
    ("metrics_audioroute", (1,)),
    ("audit_audioroute", (1,)),
    ("fallback_audioroute", (1,)),
    ("determinism_audioroute", (1,)),
    ("replay_audioroute", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
