from pathlib import Path

from backend.src.text.preprocess import create_default_preprocessor, PreprocessorConfig, Preprocessor


def test_preprocessor_basic_flow(tmp_path: Path) -> None:
    slang_path = tmp_path / "slang.json"
    slang_path.write_text('{"u": "you"}', encoding="utf-8")

    cfg = PreprocessorConfig(slang_map_path=slang_path)
    # We avoid loading spaCy model in this lightweight test by mocking if needed.
    # For now, just ensure the config can be constructed.
    assert cfg.language == "en"


def test_transform_list_and_str(monkeypatch) -> None:
    # Mock spaCy and emoji-heavy operations for a fast unit test
    class DummyNLP:
        def __call__(self, text: str):
            class DummyDoc(list):
                @property
                def text(self):
                    return " ".join(t.lemma_ for t in self)
            return [type("T", (), {"lemma_": tok}) for tok in text.split()]

    from backend.src import text as text_pkg  # type: ignore

    slang_path = Path(__file__).resolve().parents[2] / "configs" / "slang_map.json"
    cfg = PreprocessorConfig(slang_map_path=slang_path)
    pp = Preprocessor(cfg)
    monkeypatch.setattr(pp, "_nlp", DummyNLP())

    single = pp.transform("Hello @user, this is a test :)")
    many = pp.transform(["Hello @user", "This is #cool"])
    assert isinstance(single, str)
    assert isinstance(many, list)
    assert len(many) == 2


