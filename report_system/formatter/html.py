from .formatter import ReportFormatter

class HtmlFormatter(ReportFormatter):
    def format(self, header, body):
        return f"<h1>{header}</h1><pre>{body}</pre>"