from .base import ReportHandler

class LoggingHandler(ReportHandler):
    def process(self, report):
        print("Logging report...")