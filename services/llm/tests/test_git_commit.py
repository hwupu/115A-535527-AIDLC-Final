"""#17: run records name the code version they ran on, never a version they did not."""

import re

from app import main


def test_build_arg_wins(monkeypatch):
    main.git_commit.cache_clear()
    monkeypatch.setenv("GIT_COMMIT", "abc1234")
    assert main.git_commit() == "abc1234"
    main.git_commit.cache_clear()


def test_a_checkout_reads_git(monkeypatch):
    main.git_commit.cache_clear()
    monkeypatch.delenv("GIT_COMMIT", raising=False)
    assert re.fullmatch(r"[0-9a-f]{7,}(\+dirty)?", main.git_commit())
    main.git_commit.cache_clear()


def test_without_git_it_says_uncommitted(monkeypatch):
    main.git_commit.cache_clear()
    monkeypatch.delenv("GIT_COMMIT", raising=False)

    def no_git(*args, **kwargs):
        raise FileNotFoundError("git")

    monkeypatch.setattr(main.subprocess, "run", no_git)
    assert main.git_commit() == "uncommitted"
    main.git_commit.cache_clear()
