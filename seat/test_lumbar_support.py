"""
Test case for lumbar support adjustment functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestLumbarSupport(BaseSeatTest):
    """Test lumbar support adjustment functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for lumbar support test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Lumbar adjustments typically happen when parked
        self.ignition_status = "on"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for lumbar support")
        self.seat_system = "Advanced Electric Seat System"
        self.lumbar_support_level = 5  # Level 0-10 (0 = flat, 10 = maximum support)
        self.lumbar_inflation_status = "stable"
        self.lumbar_pressure = 50  # Percentage (0-100)
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.lumbar_support_level = 0
        self.lumbar_inflation_status = "deflated"
        self.lumbar_pressure = 0
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
    
    def test_increase_lumbar_support(self):
        """Test increasing lumbar support level"""
        print("Testing lumbar support increase")
        initial_level = self.lumbar_support_level
        
        # Simulate increasing lumbar support
        target_level = min(10, self.lumbar_support_level + 3)  # Increase by 3 levels
        self.adjust_lumbar_support(target_level)
        
        # Verify
        self.assertEqual(self.lumbar_support_level, target_level)
        self.assertGreater(self.lumbar_support_level, initial_level)
        self.assertEqual(self.lumbar_inflation_status, "stable")
        print("Lumbar support increase test passed")
    
    def test_decrease_lumbar_support(self):
        """Test decreasing lumbar support level"""
        print("Testing lumbar support decrease")
        initial_level = self.lumbar_support_level
        
        # Simulate decreasing lumbar support
        target_level = max(0, self.lumbar_support_level - 3)  # Decrease by 3 levels
        self.adjust_lumbar_support(target_level)
        
        # Verify
        self.assertEqual(self.lumbar_support_level, target_level)
        self.assertLess(self.lumbar_support_level, initial_level)
        self.assertEqual(self.lumbar_inflation_status, "stable")
        print("Lumbar support decrease test passed")
    
    def test_lumbar_pressure_control(self):
        """Test lumbar pressure control"""
        print("Testing lumbar pressure control")
        # Test at various support levels
        test_levels = [0, 3, 5, 7, 10]
        
        for level in test_levels:
            self.adjust_lumbar_support(level)
            # Simulate pressure reading
            reported_pressure = self.get_lumbar_pressure()
            
            # Expected pressure is proportional to support level
            expected_pressure = level * 10  # 0-100% for levels 0-10
            self.assertEqual(reported_pressure, expected_pressure)
        
        print("Lumbar pressure control test passed")
    
    def test_lumbar_support_limits(self):
        """Test lumbar support level limits"""
        print("Testing lumbar support level limits")
        # Test setting below minimum limit
        self.adjust_lumbar_support(-5)  # Should clamp to 0
        self.assertEqual(self.lumbar_support_level, 0)
        
        # Test setting above maximum limit
        self.adjust_lumbar_support(15)  # Should clamp to 10
        self.assertEqual(self.lumbar_support_level, 10)
        
        print("Lumbar support level limits test passed")
    
    def test_lumbar_inflation_deflation(self):
        """Test lumbar inflation and deflation process"""
        print("Testing lumbar inflation/deflation")
        # Start with no support
        self.adjust_lumbar_support(0)
        self.assertEqual(self.lumbar_inflation_status, "deflated")
        
        # Increase support (inflate)
        self.lumbar_inflation_status = "inflating"
        self.adjust_lumbar_support(7)
        self.assertEqual(self.lumbar_inflation_status, "stable")
        
        # Decrease support (deflate)
        self.lumbar_inflation_status = "deflating"
        self.adjust_lumbar_support(2)
        self.assertEqual(self.lumbar_inflation_status, "stable")
        
        print("Lumbar inflation/deflation test passed")
    
    def adjust_lumbar_support(self, target_level):
        """Helper method to adjust lumbar support to target level"""
        # Clamp target level to valid range
        target_level = max(0, min(10, target_level))
        
        # Simulate inflation/deflation process
        if target_level > self.lumbar_support_level:
            self.lumbar_inflation_status = "inflating"
        elif target_level < self.lumbar_support_level:
            self.lumbar_inflation_status = "deflating"
        
        # Adjust to target level
        self.lumbar_support_level = target_level
        
        # Stabilize pressure after adjustment
        self.lumbar_inflation_status = "stable"
    
    def get_lumbar_pressure(self):
        """Helper method to get lumbar pressure reading"""
        # Pressure is proportional to support level
        return self.lumbar_support_level * 10  # 0-100% for levels 0-10


if __name__ == '__main__':
    unittest.main()