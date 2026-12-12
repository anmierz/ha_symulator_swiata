"""Czujniki temperatury dla symulatora ogrzewania."""
import random
import logging
from homeassistant.components.sensor import (
    SensorEntity,
    SensorDeviceClass,
    SensorStateClass,
)
from homeassistant.const import UnitOfTemperature

_LOGGER = logging.getLogger(__name__)

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    """Rejestracja czujników temperatury."""
    async_add_entities([
        SymulatorTempSensor("symulator_temp_salon", "Symulator - Temp Salon", 19.0, 23.0),
        SymulatorTempSensor("symulator_temp_sypialnia", "Symulator - Temp Sypialnia", 18.0, 21.5),
        SymulatorTempSensor("symulator_temp_zewnetrzna", "Symulator - Temp Zewnętrzna", -3.0, 8.0),
    ])

class SymulatorTempSensor(SensorEntity):
    """Wirtualny czujnik temperatury losujący wartości z podanego zakresu."""

    def __init__(self, unique_id, name, min_val, max_val):
        self._attr_unique_id = unique_id
        self._attr_name = name
        self._min_val = min_val
        self._max_val = max_val
        self._attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS
        self._attr_device_class = SensorDeviceClass.TEMPERATURE
        self._attr_state_class = SensorStateClass.MEASUREMENT
        self._attr_native_value = round(random.uniform(self._min_val, self._max_val), 1)

    def update(self):
        """Wywoływane odświeżanie – losuje nową wartość z zakresu."""
        self._attr_native_value = round(random.uniform(self._min_val, self._max_val), 1)
        _LOGGER.debug("Czujnik [%s] wylosował nową temperaturę: %s °C", self.name, self._attr_native_value)

