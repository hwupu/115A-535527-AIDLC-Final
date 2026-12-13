from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok", "service": "stt"}


def test_invalid_audio_is_not_canned_success(monkeypatch):
    class InvalidDecoder:
        def transcribe(self, *args, **kwargs):
            raise ValueError("invalid audio")

    monkeypatch.setattr("app.main.load_model", lambda: InvalidDecoder())
    res = client.post("/transcribe", files={"audio": ("a.wav", b"x")})
    assert res.status_code == 422


def test_empty_audio():
    assert client.post("/transcribe", files={"audio": ("empty.wav", b"")}).status_code == 413


class FakeModel:
    def __init__(self, device, fail=False):
        self.device, self.fail = device, fail

    def transcribe(self, *args, **kwargs):
        if self.fail:
            raise RuntimeError("Library libcudnn_ops.so.9 is not found")
        return iter([]), None


def use_fakes(monkeypatch, cuda_count, cuda_fails=False):
    from app import main

    main.load_model.cache_clear()
    opened = []

    def fake_open(device, compute_type):
        opened.append((device, compute_type))
        return FakeModel(device, fail=cuda_fails and device == "cuda")

    monkeypatch.setattr(main, "_cuda_devices", lambda: cuda_count)
    monkeypatch.setattr(main, "_open", fake_open)
    return main, opened


def test_gpu_is_used_when_it_works(monkeypatch):
    main, opened = use_fakes(monkeypatch, cuda_count=1)
    assert main.load_model().device == "cuda"
    assert main.RUNTIME == {"device": "cuda", "compute_type": "float16"}
    main.load_model.cache_clear()


def test_falls_back_to_cpu_when_cuda_fails_at_inference(monkeypatch):
    main, opened = use_fakes(monkeypatch, cuda_count=1, cuda_fails=True)
    assert main.load_model().device == "cpu"
    assert opened == [("cuda", "float16"), ("cpu", "int8")]
    assert main.RUNTIME == {"device": "cpu", "compute_type": "int8"}
    main.load_model.cache_clear()


def test_no_gpu_means_cpu_int8_as_before(monkeypatch):
    main, opened = use_fakes(monkeypatch, cuda_count=0)
    main.load_model()
    assert opened == [("cpu", "int8")]
    main.load_model.cache_clear()


def test_cpu_can_be_forced(monkeypatch):
    main, opened = use_fakes(monkeypatch, cuda_count=1)
    monkeypatch.setattr(main, "DEVICE", "cpu")
    main.load_model()
    assert opened == [("cpu", "int8")]
    main.load_model.cache_clear()


class Recorder:
    def __init__(self):
        self.kwargs = None

    def transcribe(self, audio, **kwargs):
        self.kwargs = kwargs
        return iter([]), type("Info", (), {"duration": 1.0})()


def test_hotwords_off_sends_no_hint(monkeypatch):
    from app import main

    model = Recorder()
    monkeypatch.setattr(main, "load_model", lambda: model)
    monkeypatch.setattr(main, "HOTWORDS_ON", False)
    assert client.post("/transcribe", files={"audio": ("a.webm", b"x")}).status_code == 200
    assert model.kwargs["hotwords"] is None


def test_hotwords_on_sends_the_vocabulary_without_comments(monkeypatch):
    from app import main

    model = Recorder()
    monkeypatch.setattr(main, "load_model", lambda: model)
    monkeypatch.setattr(main, "HOTWORDS_ON", True)
    client.post("/transcribe", files={"audio": ("a.webm", b"x")})
    words = model.kwargs["hotwords"].split()
    assert {"胸悶", "瘻管", "血壓"} <= set(words)
    assert not any(w.startswith("#") for w in words)
    assert len(words) <= 30


# #89 post-correction: every 瘻管 mishearing seen so far, and sentences that must stay as they are.
def test_fistula_mishearings_are_corrected_after_dialysis():
    from app.corrections import correct

    heard = [
        "左手有洗腎揉管 不能量血壓",  # 2026-12-10 benchmark, medium with hint
        "左手有洗腎 樓管 不能量血壓",  # small with hint
        "左手有洗腎卵管 不能量血壓",  # medium without hint
        "足所有洗腎螺管,不能涼血呀",
        "左手有洗腎儒管,不能量血壓",
        "我左手有洗腎的攏管",  # 2026-12-13 demo
        "我左手有洗腎的瀧管",
        "右手有透析的毆管",
    ]
    assert all("瘻管" in correct(t) for t in heard)
    assert correct("左手有洗腎 樓管 不能量血壓") == "左手有洗腎 瘻管 不能量血壓"


def test_corrections_never_fire_without_their_context():
    from app.corrections import correct

    unchanged = [
        "左手有洗腎瘻管，不能量血壓。",  # already right
        "之前做過輸卵管結紮",
        "樓管說我昏倒在大廳",
        "家裡的水管漏管線",
        "他有洗腎",
        "洗腎後回家，樓下的管理員送我來",
    ]
    assert [correct(t) for t in unchanged] == unchanged


def test_transcribe_applies_corrections_and_the_switch_turns_them_off(monkeypatch):
    from app import main

    class Seg:
        text, start, end = "左手有洗腎樓管", 0.0, 1.0

    class Info:
        duration = 1.0

    class Model:
        def transcribe(self, *args, **kwargs):
            return iter([Seg()]), Info()

    monkeypatch.setattr(main, "load_model", lambda: Model())
    res = client.post("/transcribe", files={"audio": ("a.wav", b"x")})
    assert res.json()["segments"][0]["text"] == "左手有洗腎瘻管"
    monkeypatch.setattr(main, "CORRECTIONS_ON", False)
    res = client.post("/transcribe", files={"audio": ("a.wav", b"x")})
    assert res.json()["segments"][0]["text"] == "左手有洗腎樓管"


def test_clinician_check_sheet_lists_exactly_the_hotwords():
    """docs/cp3/STT_TERMS_CHECK.md must show the clinician the list the service uses."""
    from pathlib import Path

    from app.main import HOTWORDS_FILE

    sheet = Path(__file__).resolve().parents[3] / "docs" / "cp3" / "STT_TERMS_CHECK.md"
    lines = HOTWORDS_FILE.read_text(encoding="utf-8").splitlines()
    words = [w.strip() for w in lines if w.strip() and not w.startswith("#")]
    rows = [r.split("|") for r in sheet.read_text(encoding="utf-8").splitlines()]
    listed = [r[2].strip() for r in rows if len(r) > 2 and r[1].strip().isdigit()]
    assert listed == words
