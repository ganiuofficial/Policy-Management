class Policyholder:
    def __init__(self, policyholder_id, name, status="active"):
        self.policyholder_id = policyholder_id
        self.name = name
        self.status = status

    # Register (set to active)
    def register(self):
        self.status = "active"

    # Suspend
    def suspend(self):
        self.status = "suspended"

    # Reactivate
    def reactivate(self):
        self.status = "active"

    # Display policyholder details
    def display(self):
        print(f"Policyholder ID: {self.policyholder_id}")
        print(f"Name: {self.name}")
        print(f"Status: {self.status}")
