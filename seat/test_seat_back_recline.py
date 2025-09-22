"""
Test case for seat back recline adjustment functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatBackRecline(BaseSeatTest):
    """Test seat back recline adjustment functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat back recline test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Seat back adjustments typically happen when parked
        self.ignition_status = "on"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for back recline")
        self.seat_system = "Advanced Electric Seat System"
        self.back_recline_angle = 50  # Percentage (0 = upright, 100 = fully reclined)
        self.recline_motor_status = "idle"
        self.recline_sensor_status = "ok"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.back_recline_angle = 0
        self.recline_motor_status = "off"
        self.recline_sensor_status = "unknown"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
    
    def test_increase_recline_angle(self):
        """Test increasing back recline angle"""
        print("Testing back recline increase")
        initial_angle = self.back_recline_angle
        
        # Simulate increasing recline angle
        target_angle = min(100, self.back_recline_angle + 20)  # Increase by 20%
        self.adjust_back_recline(target_angle)
        
        # Verify
        self.assertEqual(self.back_recline_angle, target_angle)
        self.assertGreater(self.back_recline_angle, initial_angle)
        self.assertEqual(self.recline_motor_status, "idle")
        print("Back recline increase test passed")
    
    def test_decrease_recline_angle(self):
        """Test decreasing back recline angle"""
        print("Testing back recline decrease")
        initial_angle = self.back_recline_angle
        
        # Simulate decreasing recline angle
        target_angle = max(0, self.back_recline_angle - 20)  # Decrease by 20%
        self.adjust_back_recline(target_angle)
        
        # Verify
        self.assertEqual(self.back_recline_angle, target_angle)
        self.assertLess(self.back_recline_angle, initial_angle)
        self.assertEqual(self.recline_motor_status, "idle")
        print("Back recline decrease test passed")
    
    def test_recline_sensor_accuracy(self):
        """Test back recline sensor accuracy"""
        print("Testing recline sensor accuracy")
        # Test at various recline angles
        test_angles = [0, 25, 50, 75, 100]
        
        for angle in test_angles:
            self.adjust_back_recline(angle)
            # Simulate sensor reading
            reported_angle = self.get_recline_sensor_reading()
            
            # Verify sensor accuracy (within 2% tolerance)
            self.assertAlmostEqual(reported_angle, angle, delta=2)
        
        print("Recline sensor accuracy test passed")
    
    def test_recline_movement_limits(self):
        """Test seat back recline movement limits"""
        print("Testing seat back recline movement limits")
        # Test moving beyond upright limit
        self.adjust_back_recline(-10)  # Should clamp to 0
        self.assertEqual(self.back_recline_angle, 0)
        
        # Test moving beyond fully reclined limit
        self.adjust_back_recline(110)  # Should clamp to 100
        self.assertEqual(self.back_recline_angle, 100)
        
        print("Seat back recline movement limits test passed")
    
    def test_safe_driving_position(self):
        """Test that seat back doesn't recline too far while driving"""
        print("Testing safe driving position")
        # Simulate driving condition
        self.is_driving = True
        
        # Try to recline significantly
        original_angle = self.back_recline_angle
        self.adjust_back_recline(80)  # Try to recline to 80%
        
        # In driving mode, recline should be limited
        # Maximum recline while driving might be limited to 30%
        self.assertLessEqual(self.back_recline_angle, 30)
        print("Safe driving position test passed")
    
    def adjust_back_recline(self, target_angle):
        """Helper method to adjust back recline to target angle"""
        # Clamp target angle to valid range
        target_angle = max(0, min(100, target_angle))
        
        # If driving, limit recline for safety
        if self.is_driving:
            target_angle = min(30, target_angle)  # Limit to 30% while driving
        
        # Simulate motor movement
        self.recline_motor_status = "moving"
        
        # Adjust to target angle
        self.back_recline_angle = target_angle
        
        # Motor stops after reaching target
        self.recline_motor_status = "idle"
    
    def get_recline_sensor_reading(self):
        """Helper method to get recline sensor reading"""
        # Simulate sensor reading with small potential error
        import random
        error = random.uniform(-1, 1)
        return max(0, min(100, self.back_recline_angle + error))


if __name__ == '__main__':
    unittest.main()