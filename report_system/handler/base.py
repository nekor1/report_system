class ReportHandler:
    def __init__(self, next_handler=None):
        self.next = next_handler

    def set_next(self, handler):
        self.next = handler
        return handler

    def handle(self, report):
        self.process(report)
        if self.next:
            self.next.handle(report)

    def process(self, report):
        raise NotImplementedError