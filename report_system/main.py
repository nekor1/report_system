from datetime import datetime

from generator.sales_report import SalesReport
from formatter.html import HtmlFormatter
from handler.logging import LoggingHandler
from handler.email import EmailHandler
from handler.archive import ArchiveHandler

# Chain
handler = LoggingHandler()
handler.set_next(EmailHandler()).set_next(ArchiveHandler())

# Strategy
formatter = HtmlFormatter()

# Template Method
report = SalesReport(formatter, handler)

result = report.generate(datetime.now(), datetime.now())

print(result)