"""Authorizing dangerous modules logs a single warning at construction."""

import logging

from smolagents.local_python_executor import DANGEROUS_MODULES, LocalPythonExecutor


def test_warns_on_dangerous_import(caplog):
    assert "subprocess" in DANGEROUS_MODULES
    with caplog.at_level(logging.WARNING, logger="smolagents.local_python_executor"):
        LocalPythonExecutor(["subprocess"])
    assert len([r for r in caplog.records if "not a sandbox" in r.message]) == 1


def test_no_warning_for_safe_import(caplog):
    with caplog.at_level(logging.WARNING, logger="smolagents.local_python_executor"):
        LocalPythonExecutor(["math"])
    assert not [r for r in caplog.records if "not a sandbox" in r.message]
