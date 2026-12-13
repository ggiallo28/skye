"""Basic test to verify test infrastructure."""


def test_import_skye():
    """Test that skye package can be imported."""
    import skye

    assert skye.__version__ == "0.4.0"


def test_import_interfaces():
    """Test that interfaces module can be imported."""
    import skye.base.interfaces

    assert skye.base.interfaces is not None


def test_import_providers():
    """Test that providers module can be imported."""
    import skye.models

    assert skye.models is not None


def test_a_warning_of_skye_prints_nothing_when_the_application_configured_no_logging():
    import subprocess
    import sys

    code = "import logging, skye; logging.getLogger('skye.models').warning('model invocation')"
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)
    assert done.stderr == ""
