from datetime import datetime
from report_system.generator.sales_report import SalesReport
from report_system.formatter.text import TextFormatter
from report_system.handler.logging import LoggingHandler

def test_sales_report_generation():
    handler = LoggingHandler()
    formatter = TextFormatter()

    report = SalesReport(formatter, handler)

    result = report.generate(datetime.now(), datetime.now())

    assert "SALES REPORT" in result
    assert "Total" in result