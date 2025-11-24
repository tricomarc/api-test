import time
from models.pet import Pet
from faker import Faker

fake = Faker()

class PetFactory:

    @staticmethod
    def valid_pet():
        return Pet(
            pet_id=int(time.time()),
            name=fake.first_name(),
            status="available"
        )

    @staticmethod
    def invalid_pet():
        return Pet(
            pet_id="id_mascota",          # ID inválido
            name=2025,            # Nombre vacío
            status=None      # Status inválido
        )
