from .abstract_report import AbstractReportGenerator

class InventoryReport(AbstractReportGenerator):
    def build_header(self, from_date, to_date):
        return f"=== INVENTORY REPORT ===\nPeriod: {from_date} - {to_date}"

    def fetch_data(self, from_date, to_date):
        return [{"name": "ItemA", "stock": 10}, {"name": "ItemB", "stock": 5}]

    def build_body(self, data):
        return "\n".join(
            f"{i['name']}: {i['stock']} units" for i in data
        )