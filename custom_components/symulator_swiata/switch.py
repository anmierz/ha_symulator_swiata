"""Przełącznik pieca dla symulatora ogrzewania."""
import logging
from homeassistant.components.switch import SwitchEntity

_LOGGER = logging.getLogger(__name__)

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    """Rejestracja przełącznika pieca."""
    async_add_entities([
        SymulatorPiecSwitch("symulator_piec_switch", "Symulator - Piec")
    ])

class SymulatorPiecSwitch(SwitchEntity):
    """Wirtualny przełącznik pieca logujący wykonanie akcji."""

    def __init__(self, unique_id, name):
        self._attr_unique_id = unique_id
        self._attr_name = name
        self._attr_is_on = False
        self._attr_icon = "mdi:fire"

    def turn_on(self, **kwargs):
        """Włączenie pieca i wpis do logów."""
        self._attr_is_on = True
        _LOGGER.info("🔥 [SYMULATOR PIECA] Akcja: PRZEKAŹNIK WŁĄCZONY (turn_on)")
        self.schedule_update_ha_state()

    def turn_off(self, **kwargs):
        """Wyłączenie pieca i wpis do logów."""
        self._attr_is_on = False
        _LOGGER.info("❄️ [SYMULATOR PIECA] Akcja: PRZEKAŹNIK WYŁĄCZONY (turn_off)")
        self.schedule_update_ha_state()
