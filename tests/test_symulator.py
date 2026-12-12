"""Testy dymne (smoke tests) dla symulatora ogrzewania."""
import sys
from pathlib import Path

# Dodanie ścieżki projektu do sys.path, aby Python widział folder custom_components
sys.path.insert(0, str(Path(__file__).parent.parent))

from custom_components.symulator_swiata.sensor import SymulatorTempSensor
from custom_components.symulator_swiata.switch import SymulatorPiecSwitch


def test_import_klas():
    """Test 1: Sprawdzenie czy klasy istnieją i dają się załadować."""
    assert SymulatorTempSensor is not None
    assert SymulatorPiecSwitch is not None


def test_czujnik_temperatury_smoke():
    """Test 2: Utworzenie czujnika i sprawdzenie losowania wartości z zakresu."""
    sensor = SymulatorTempSensor("test_sensor_id", "Test Salon", 18.0, 22.0)
    
    # Sprawdzamy czy nazwa i ID zostały przypisane
    assert sensor.name == "Test Salon"
    assert sensor.unique_id == "test_sensor_id"
    
    # Sprawdzamy czy wartość początkowa mieści się w zakreślonych granicach
    val = sensor.native_value
    assert 18.0 <= val <= 22.0

    # Wywołujemy update() i sprawdzamy czy nowa wartość też jest poprawna
    sensor.update()
    new_val = sensor.native_value
    assert 18.0 <= new_val <= 22.0


def test_przelacznik_pieca_smoke():
    """Test 3: Utworzenie przełącznika pieca i zmiana stanów."""
    switch = SymulatorPiecSwitch("test_switch_id", "Test Piec")
    
    assert switch.name == "Test Piec"
    assert switch.is_on is False  # Stan domyślny

    # Zmiana stanu i weryfikacja
    switch._attr_is_on = True
    assert switch.is_on is True

    switch._attr_is_on = False
    assert switch.is_on is False
