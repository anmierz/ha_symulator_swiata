"""Inicjalizacja integracji Symulator Ogrzewania."""
import logging

_LOGGER = logging.getLogger(__name__)
DOMAIN = "symulator_ogrzewania"

async def async_setup(hass, config):
    """Inicjalizacja komponentu z pliku configuration.yaml."""
    _LOGGER.info("🤖 Integracja Symulator Ogrzewania została załadowana.")
    return True

