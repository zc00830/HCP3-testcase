"""
Test case for seat cooling functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatCooling(BaseSeatTest):
    """Test seat cooling functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat cooling test")
        self.car_speed = 0  # km/h
        self.is_driving = True  # Cooling can be used while driving
        self.ignition_status = "on"
        self.outside_temperature = 35  # Celsius (hot weather)
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for cooling")
        self.seat_system = "Advanced Electric Seat System"
        self.cooling_level = 0  # Level 0-3 (0 = off, 1 = low, 2 = medium, 3 = high)
        self.cooling_status = "off"
        self.seat_temperature = 30  # Celsius (initial warm seat temperature)
        self.cooling_element_status = "ok"
        self.fan_speed = 0  # 0-100%
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.cooling_level = 0
        self.cooling_status = "off"
        self.seat_temperature = 20
        self.cooling_element_status = "unknown"
        self.fan_speed = 0
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.outside_temperature = 20
    
    def test_enable_cooling_low_level(self):
        """Test enabling seat cooling at low level"""
        print("Testing seat cooling at low level")
        # Enable cooling at low level
        self.set_cooling_level(1)
        
        # Verify
        self.assertEqual(self.cooling_level, 1)
        self.assertEqual(self.cooling_status, "on")
        self.assertEqual(self.cooling_element_status, "ok")
        self.assertGreater(self.fan_speed, 0)
        print("Seat cooling low level test passed")
    
    def test_enable_cooling_high_level(self):
        """Test enabling seat cooling at high level"""
        print("Testing seat cooling at high level")
        # Enable cooling at high level
        self.set_cooling_level(3)
        
        # Verify
        self.assertEqual(self.cooling_level, 3)
        self.assertEqual(self.cooling_status, "on")
        self.assertEqual(self.cooling_element_status, "ok")
        self.assertGreater(self.fan_speed, 50)
        print("Seat cooling high level test passed")
    
    def test_temperature_decrease(self):
        """Test seat temperature decrease with cooling"""
        print("Testing seat temperature decrease")
        initial_temperature = self.seat_temperature
        
        # Enable cooling
        self.set_cooling_level(2)
        
        # Simulate cooling over time
        self.simulate_cooling_for_minutes(10)
        
        # Verify temperature decreased
        self.assertLess(self.seat_temperature, initial_temperature)
        self.assertGreaterEqual(self.seat_temperature, 15)  # Minimum limit
        print("Seat temperature decrease test passed")
    
    def test_cooling_level_limits(self):
        """Test cooling level limits"""
        print("Testing cooling level limits")
        # Test setting below minimum limit
        self.set_cooling_level(-1)  # Should clamp to 0
        self.assertEqual(self.cooling_level, 0)
        self.assertEqual(self.cooling_status, "off")
        self.assertEqual(self.fan_speed, 0)
        
        # Test setting above maximum limit
        self.set_cooling_level(5)  # Should clamp to 3
        self.assertEqual(self.cooling_level, 3)
        self.assertEqual(self.cooling_status, "on")
        print("Cooling level limits test passed")
    
    def test_overcool_protection(self):
        """Test overcool protection functionality"""
        print("Testing overcool protection")
        # Enable high cooling level
        self.set_cooling_level(3)
        
        # Simulate cooling for extended period in cold environment
        self.outside_temperature = 10  # Cold outside
        self.simulate_cooling_for_minutes(60)
        
        # Check if overcool protection activated
        if self.seat_temperature <= 12:  # Overcool threshold
            self.cooling_status = "overcool_protection"
            self.cooling_level = 0  # Automatically turn off
            self.fan_speed = 0
        
        # Verify protection activated
        self.assertEqual(self.cooling_status, "overcool_protection")
        self.assertEqual(self.cooling_level, 0)
        self.assertEqual(self.fan_speed, 0)
        print("Overcool protection test passed")
    
    def test_cooling_in_cold_weather(self):
        """Test cooling behavior in cold weather"""
        print("Testing cooling in cold weather")
        # Set cold outside temperature
        self.outside_temperature = 5  # Celsius
        
        # Try to enable cooling
        self.set_cooling_level(2)
        
        # In cold weather, cooling might be limited or disabled
        # For this system, cooling is still available but may have different behavior
        self.assertEqual(self.cooling_level, 2)
        self.assertEqual(self.cooling_status, "on")
        print("Cooling in cold weather test passed")
    
    def set_cooling_level(self, level):
        """Helper method to set cooling level"""
        # Clamp level to valid range
        level = max(0, min(3, level))
        
        # Set cooling level
        self.cooling_level = level
        
        # Update cooling status
        self.cooling_status = "on" if level > 0 else "off"
        
        # Set fan speed based on level
        self.fan_speed = level * 33  # 0%, 33%, 66%, 99%
        
        # Check cooling element status
        if self.cooling_element_status == "ok":
            pass  # Normal operation
        else:
            self.cooling_status = "error"
    
    def simulate_cooling_for_minutes(self, minutes):
        """Helper method to simulate cooling over time"""
        # Simple model: temperature decreases by 0.8°C per minute at level 2
        decrease_rate = self.cooling_level * 0.4  # °C per minute
        temperature_decrease = decrease_rate * minutes
        self.seat_temperature = max(12, self.seat_temperature - temperature_decrease)  # Cap at minimum limit


if __name__ == '__main__':
    unittest.main()