from .abstract_report import AbstractReportGenerator

class SalesReport(AbstractReportGenerator):
    def build_header(self, from_date, to_date):
        return f"=== SALES REPORT ===\nPeriod: {from_date} - {to_date}"

    def fetch_data(self, from_date, to_date):
        return [{"id": 1, "amount": 100}, {"id": 2, "amount": 200}]

    def build_body(self, data):
        total = 0
        lines = []

        for s in data:
            lines.append(f"{s['id']}: {s['amount']}")
            total += s["amount"]

        lines.append(f"Total: {total}")
        return "\n".join(lines)