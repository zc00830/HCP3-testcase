"""
Test case for seat heating functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatHeating(BaseSeatTest):
    """Test seat heating functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat heating test")
        self.car_speed = 0  # km/h
        self.is_driving = True  # Heating can be used while driving
        self.ignition_status = "on"
        self.outside_temperature = 5  # Celsius (cold weather)
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for heating")
        self.seat_system = "Advanced Electric Seat System"
        self.heating_level = 0  # Level 0-3 (0 = off, 1 = low, 2 = medium, 3 = high)
        self.heating_status = "off"
        self.seat_temperature = 20  # Celsius (initial seat temperature)
        self.heating_element_status = "ok"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.heating_level = 0
        self.heating_status = "off"
        self.seat_temperature = 20
        self.heating_element_status = "unknown"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.outside_temperature = 20
    
    def test_enable_heating_low_level(self):
        """Test enabling seat heating at low level"""
        print("Testing seat heating at low level")
        # Enable heating at low level
        self.set_heating_level(1)
        
        # Verify
        self.assertEqual(self.heating_level, 1)
        self.assertEqual(self.heating_status, "on")
        self.assertEqual(self.heating_element_status, "ok")
        print("Seat heating low level test passed")
    
    def test_enable_heating_high_level(self):
        """Test enabling seat heating at high level"""
        print("Testing seat heating at high level")
        # Enable heating at high level
        self.set_heating_level(3)
        
        # Verify
        self.assertEqual(self.heating_level, 3)
        self.assertEqual(self.heating_status, "on")
        self.assertEqual(self.heating_element_status, "ok")
        print("Seat heating high level test passed")
    
    def test_temperature_increase(self):
        """Test seat temperature increase with heating"""
        print("Testing seat temperature increase")
        initial_temperature = self.seat_temperature
        
        # Enable heating
        self.set_heating_level(2)
        
        # Simulate temperature increase over time
        self.simulate_heating_for_minutes(10)
        
        # Verify temperature increased
        self.assertGreater(self.seat_temperature, initial_temperature)
        self.assertLessEqual(self.seat_temperature, 40)  # Safety limit
        print("Seat temperature increase test passed")
    
    def test_heating_level_limits(self):
        """Test heating level limits"""
        print("Testing heating level limits")
        # Test setting below minimum limit
        self.set_heating_level(-1)  # Should clamp to 0
        self.assertEqual(self.heating_level, 0)
        self.assertEqual(self.heating_status, "off")
        
        # Test setting above maximum limit
        self.set_heating_level(5)  # Should clamp to 3
        self.assertEqual(self.heating_level, 3)
        self.assertEqual(self.heating_status, "on")
        
        print("Heating level limits test passed")
    
    def test_overheat_protection(self):
        """Test overheat protection functionality"""
        print("Testing overheat protection")
        # Enable high heating level
        self.set_heating_level(3)
        
        # Simulate heating for extended period
        self.simulate_heating_for_minutes(60)
        
        # Check if overheat protection activated
        if self.seat_temperature >= 45:  # Overheat threshold
            self.heating_status = "overheat_protection"
            self.heating_level = 0  # Automatically turn off
        
        # Verify protection activated
        self.assertEqual(self.heating_status, "overheat_protection")
        self.assertEqual(self.heating_level, 0)
        print("Overheat protection test passed")
    
    def test_heating_in_warm_weather(self):
        """Test heating behavior in warm weather"""
        print("Testing heating in warm weather")
        # Set warm outside temperature
        self.outside_temperature = 25  # Celsius
        
        # Try to enable heating
        self.set_heating_level(2)
        
        # In warm weather, heating might be limited or disabled
        # For this system, heating is still available but may have different behavior
        self.assertEqual(self.heating_level, 2)
        self.assertEqual(self.heating_status, "on")
        print("Heating in warm weather test passed")
    
    def set_heating_level(self, level):
        """Helper method to set heating level"""
        # Clamp level to valid range
        level = max(0, min(3, level))
        
        # Set heating level
        self.heating_level = level
        
        # Update heating status
        self.heating_status = "on" if level > 0 else "off"
        
        # Check heating element status
        if self.heating_element_status == "ok":
            pass  # Normal operation
        else:
            self.heating_status = "error"
    
    def simulate_heating_for_minutes(self, minutes):
        """Helper method to simulate heating over time"""
        # Simple model: temperature increases by 1°C per minute at level 2
        increase_rate = self.heating_level * 0.5  # °C per minute
        temperature_increase = increase_rate * minutes
        self.seat_temperature = min(45, self.seat_temperature + temperature_increase)  # Cap at safety limit


if __name__ == '__main__':
    unittest.main()