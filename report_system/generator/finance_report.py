from .abstract_report import AbstractReportGenerator

class FinanceReport(AbstractReportGenerator):
    def build_header(self, from_date, to_date):
        return f"=== FINANCE REPORT ===\nPeriod: {from_date} - {to_date}"

    def fetch_data(self, from_date, to_date):
        return [{"id": 1, "amount": 500}, {"id": 2, "amount": 700}]

    def build_body(self, data):
        return "\n".join(
            f"{t['id']}: {t['amount']}" for t in data
        )