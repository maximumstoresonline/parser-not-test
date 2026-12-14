"""Общая настройка тестов.

С 14.12.2026 экран «Мониторинг BSR» показывает табличку «переехал в PPC Scorecard».
Старые тесты проверяют прежний экран, поэтому по умолчанию включаем его (переменная BSR_MONITORING_OLD_OK);
сама табличка проверяется в test_dashboard_moved.py.
"""

import os

os.environ.setdefault("BSR_MONITORING_OLD_OK", "1")
