class Pet:
    def __init__(self, pet_id, name, status):
        self.id = pet_id
        self.name = name
        self.status = status

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status
        }
