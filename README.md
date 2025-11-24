# Prueba Técnica – PetStore API

---

## Descripción del Proyecto
Este repositorio contiene una suite de pruebas automatizadas para la API pública **PetStore Swagger**, diseñada bajo un enfoque **SOM (Service Object Model)** para asegurar:

- Alta mantenibilidad  
- Reutilización de componentes  
- Escalabilidad  
- Reportería profesional con Allure  

El objetivo es validar escenarios positivos y negativos sobre los endpoints principales:  
**POST, GET, PUT y DELETE**.

---

## Estructura del Proyecto

### Descripción de Carpetas

#### `config/`
Configuraciones globales del proyecto como URLs base.  
- `api_config.py` Define `BASE_URL`.

#### `models/`
Modelos que representan los objetos de negocio.  
- `pet.py` Modelo de datos de una mascota.

#### `factories/`
Generación de datos dinámicos usando Faker.  
- `pet_factory.py` Genera mascotas válidas e inválidas.

#### `tests/`
Ubicación de los tests automatizados.  
- `test_pet_endpoints.py` Pruebas con Pytest + Allure.

---

## Tecnologías Utilizadas

| Componente | Versión recomendada |
|-----------|-----------------------|
| Python | 3.10+ |
| Pytest | Última versión |
| Requests | 2.x |
| Allure | 2.x |
| Faker | 19+ |

---

## Instalación del Entorno

### 1. Crear y activar entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate    # macOS / Linux
venv\Scripts\activate       # Windows