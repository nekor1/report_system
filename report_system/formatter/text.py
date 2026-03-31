from .formatter import ReportFormatter

class TextFormatter(ReportFormatter):
    def format(self, header, body):
        return f"{header}\n{body}"