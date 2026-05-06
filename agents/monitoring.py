from data.simulate import generate_event


class MonitoringAgent:
    """Pulls (here: synthesizes) raw security events from the environment."""

    name = "monitoring"

    def collect(self):
        return generate_event()
