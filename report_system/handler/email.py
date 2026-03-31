from .base import ReportHandler

class EmailHandler(ReportHandler):
    def process(self, report):
        print("Sending email...")