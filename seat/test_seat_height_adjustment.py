"""
Test case for seat height adjustment functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatHeightAdjustment(BaseSeatTest):
    """Test seat height adjustment functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat height adjustment test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Seat height adjustments typically happen when parked
        self.ignition_status = "on"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for height adjustment")
        self.seat_system = "Advanced Electric Seat System"
        self.seat_height = 50  # Percentage (0 = lowest, 100 = highest)
        self.height_motor_status = "idle"
        self.height_sensor_status = "ok"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.seat_height = 0
        self.height_motor_status = "off"
        self.height_sensor_status = "unknown"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
    
    def test_increase_seat_height(self):
        """Test increasing seat height"""
        print("Testing seat height increase")
        initial_height = self.seat_height
        
        # Simulate increasing seat height
        target_height = min(100, self.seat_height + 20)  # Increase by 20%
        self.adjust_seat_height(target_height)
        
        # Verify
        self.assertEqual(self.seat_height, target_height)
        self.assertGreater(self.seat_height, initial_height)
        self.assertEqual(self.height_motor_status, "idle")
        print("Seat height increase test passed")
    
    def test_decrease_seat_height(self):
        """Test decreasing seat height"""
        print("Testing seat height decrease")
        initial_height = self.seat_height
        
        # Simulate decreasing seat height
        target_height = max(0, self.seat_height - 20)  # Decrease by 20%
        self.adjust_seat_height(target_height)
        
        # Verify
        self.assertEqual(self.seat_height, target_height)
        self.assertLess(self.seat_height, initial_height)
        self.assertEqual(self.height_motor_status, "idle")
        print("Seat height decrease test passed")
    
    def test_height_sensor_accuracy(self):
        """Test seat height sensor accuracy"""
        print("Testing height sensor accuracy")
        # Test at various height positions
        test_heights = [0, 25, 50, 75, 100]
        
        for height in test_heights:
            self.adjust_seat_height(height)
            # Simulate sensor reading
            reported_height = self.get_height_sensor_reading()
            
            # Verify sensor accuracy (within 2% tolerance)
            self.assertAlmostEqual(reported_height, height, delta=2)
        
        print("Height sensor accuracy test passed")
    
    def test_height_movement_limits(self):
        """Test seat height movement limits"""
        print("Testing seat height movement limits")
        # Test moving below minimum limit
        self.adjust_seat_height(-10)  # Should clamp to 0
        self.assertEqual(self.seat_height, 0)
        
        # Test moving above maximum limit
        self.adjust_seat_height(110)  # Should clamp to 100
        self.assertEqual(self.seat_height, 100)
        
        print("Seat height movement limits test passed")
    
    def adjust_seat_height(self, target_height):
        """Helper method to adjust seat height to target position"""
        # Clamp target height to valid range
        target_height = max(0, min(100, target_height))
        
        # Simulate motor movement
        self.height_motor_status = "moving"
        
        # Adjust to target height
        self.seat_height = target_height
        
        # Motor stops after reaching target
        self.height_motor_status = "idle"
    
    def get_height_sensor_reading(self):
        """Helper method to get height sensor reading"""
        # Simulate sensor reading with small potential error
        import random
        error = random.uniform(-1, 1)
        return max(0, min(100, self.seat_height + error))


if __name__ == '__main__':
    unittest.main()