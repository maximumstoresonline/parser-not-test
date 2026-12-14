"""Мониторинг BSR переехал в PPC Scorecard: вместо дашборда — табличка со ссылкой, Best Seller работает."""

from test_dashboard_access import dash, run  # noqa: F401

LINK = "https://scorecard.maximumstores.online/#/competitors"


def test_monitoring_shows_the_moved_notice(dash, monkeypatch):  # noqa: F811
    monkeypatch.delenv("BSR_MONITORING_OLD_OK", raising=False)
    at = run()
    assert not at.exception
    text = " ".join(m.value for m in at.markdown)
    assert "Мониторинг BSR переехал" in text and LINK in text
    assert not at.tabs, "вкладки старого мониторинга не рисуются"


def test_best_seller_section_is_still_offered(dash, monkeypatch):  # noqa: F811
    monkeypatch.delenv("BSR_MONITORING_OLD_OK", raising=False)
    at = run()
    assert "Best Seller подкатегории" in at.radio[0].options
