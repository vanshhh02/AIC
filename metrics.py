import time

class IncidentMetrics:
    def __init__(self):
        self.start_time = time.time()

    def resolution_time(self):
        return round(time.time() - self.start_time, 2)
