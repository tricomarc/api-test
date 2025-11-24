import requests
import allure
from config.api_config import BASE_URL
from factories.pet_factory import PetFactory


@allure.epic("PetStore API")
class TestPetEndpoints:

    # -------------------------------
    # POST /pet
    # -------------------------------
    @allure.feature("Crear mascota (POST /pet)")
    def test_crear_mascota_valida(self):
        """Crear una mascota válida debería retornar 200"""
        pet = PetFactory.valid_pet()

        try:
            response = requests.post(f"{BASE_URL}/pet", json=pet.to_dict())

            allure.attach(
                response.text,
                name="Respuesta del servidor",
                attachment_type=allure.attachment_type.JSON
            )

            assert response.status_code == 200, "El código de estado debería ser 200"
            body = response.json()
            assert body["name"] == pet.name
            assert body["status"] == pet.status

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    @allure.feature("Crear mascota inválida (POST /pet)")
    def test_crear_mascota_invalida(self):
        """Crear una mascota inválida debería responder 400 o 500"""
        pet = PetFactory.invalid_pet()

        try:
            response = requests.post(f"{BASE_URL}/pet", json=pet.to_dict())

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code in [400, 500], \
                "Para datos inválidos se espera 400 o 500"

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    # -------------------------------
    # GET /pet/{id}
    # -------------------------------
    @allure.feature("Obtener mascota (GET /pet/{id})")
    def test_obtener_mascota_valida(self):
        """Obtener una mascota existente debería retornar 200"""
        pet = PetFactory.valid_pet()
        requests.post(f"{BASE_URL}/pet", json=pet.to_dict())

        try:
            response = requests.get(f"{BASE_URL}/pet/{pet.id}")

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code == 200
            body = response.json()
            assert body["id"] == pet.id
            assert body["name"] == pet.name

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    @allure.feature("Obtener mascota no existente (GET /pet/{id})")
    def test_obtener_mascota_inexistente(self):
        """Consultar una mascota que no existe debería retornar 404"""
        try:
            response = requests.get(f"{BASE_URL}/pet/99999999")

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code == 404

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    # -------------------------------
    # PUT /pet
    # -------------------------------
    @allure.feature("Actualizar mascota (PUT /pet)")
    def test_actualizar_mascota_valida(self):
        """Actualizar una mascota existente debería retornar 200"""
        pet = PetFactory.valid_pet()
        requests.post(f"{BASE_URL}/pet", json=pet.to_dict())

        pet.status = "sold"

        try:
            response = requests.put(f"{BASE_URL}/pet", json=pet.to_dict())

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code == 200
            assert response.json()["status"] == "sold"

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    @allure.feature("Actualizar mascota inválida (PUT /pet)")
    def test_actualizar_mascota_invalida(self):
        """Actualizar una mascota inválida debería retornar 400 o 500"""
        pet = PetFactory.invalid_pet()

        try:
            response = requests.put(f"{BASE_URL}/pet", json=pet.to_dict())

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code in [400, 500]

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    # -------------------------------
    # DELETE /pet/{id}
    # -------------------------------
    @allure.feature("Eliminar mascota (DELETE /pet/{id})")
    def test_eliminar_mascota_valida(self):
        """Eliminar una mascota existente debería retornar 200"""
        pet = PetFactory.valid_pet()
        requests.post(f"{BASE_URL}/pet", json=pet.to_dict())

        try:
            response = requests.delete(f"{BASE_URL}/pet/{pet.id}")

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code == 200
            assert response.json()["message"] == str(pet.id)

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e

    @allure.feature("Eliminar mascota inexistente (DELETE /pet/{id})")
    def test_eliminar_mascota_inexistente(self):
        """Intentar eliminar una mascota no existente debería retornar 404 o 400"""
        try:
            response = requests.delete(f"{BASE_URL}/pet/99999999")

            allure.attach(response.text, "Respuesta del servidor", allure.attachment_type.JSON)

            assert response.status_code in [404, 400]

        except Exception as e:
            allure.attach(str(e), "Error de excepción", allure.attachment_type.TEXT)
            raise e
