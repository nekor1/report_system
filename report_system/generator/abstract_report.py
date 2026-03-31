class AbstractReportGenerator:
    def __init__(self, formatter, handler):
        self.formatter = formatter
        self.handler = handler

    # TEMPLATE METHOD
    def generate(self, from_date, to_date):
        header = self.build_header(from_date, to_date)
        data = self.fetch_data(from_date, to_date)

        if not data:
            return "No data"

        body = self.build_body(data)
        result = self.formatter.format(header, body)

        self.handler.handle(result)

        return result

    def build_header(self, from_date, to_date):
        raise NotImplementedError

    def fetch_data(self, from_date, to_date):
        raise NotImplementedError

    def build_body(self, data):
        raise NotImplementedError