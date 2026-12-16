"""
_plotter: every plot method writes an HTML file and, in Jupyter, also shows
the figure inline.

Showing it inline needs nbformat. In December 2026 a notebook without
nbformat stopped with "Mime type rendering requires nbformat>=4.2.0" and the
HTML file was never written, because it was written after the inline display.
"""
import plotly.graph_objects as go
import pytest

from hypatia.analysis import plots


def figure():
    return go.Figure(go.Bar(x=["a", "b"], y=[1, 2]))


def test_html_is_written_outside_jupyter(tmp_path, monkeypatch):
    monkeypatch.setattr(plots, "run_from_jupyter", lambda: False)
    path = tmp_path / "plot.html"
    plots._plotter(figure(), {"title": "test"}, str(path))
    assert path.exists()


def test_inline_display_failure_keeps_the_file_and_warns(tmp_path, monkeypatch):
    def no_nbformat(*args, **kwargs):
        raise ValueError("Mime type rendering requires nbformat>=4.2.0 but it is not installed")

    monkeypatch.setattr(plots, "run_from_jupyter", lambda: True)
    monkeypatch.setattr(plots.pltly, "init_notebook_mode", lambda **kwargs: None)
    monkeypatch.setattr(plots.pltly, "iplot", no_nbformat)
    path = tmp_path / "plot.html"
    with pytest.warns(UserWarning, match="pip install nbformat"):
        plots._plotter(figure(), {"title": "test"}, str(path))
    assert path.exists()
