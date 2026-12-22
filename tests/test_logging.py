import logging

import pytest

from wikidash.logging import create_logger


def test_each_message_is_printed_once(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    root = logging.getLogger()
    monkeypatch.setattr(root, "handlers", [])
    monkeypatch.setattr(root, "level", root.level)

    log = create_logger("wikidash.test_logging")
    create_logger(None)
    create_logger(None)
    log.info("hello")

    assert capsys.readouterr().err.count("hello") == 1
