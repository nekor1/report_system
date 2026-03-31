from .base import ReportHandler

class ArchiveHandler(ReportHandler):
    def process(self, report):
        print("Archiving report...")