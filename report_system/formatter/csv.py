from .formatter import ReportFormatter

class CsvFormatter(ReportFormatter):
    def format(self, header, body):
        return header.replace(" ", ",") + "\n" + body.replace(" ", ",")