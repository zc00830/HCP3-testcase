"""
Test case for basic seat position adjustment functionality in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatPositionAdjustment(BaseSeatTest):
    """Test basic seat position adjustment functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat position adjustment test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # For safety, seat adjustments typically happen when parked
        self.ignition_status = "on"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for position adjustment")
        self.seat_system = "Advanced Electric Seat System"
        self.seat_position = 50  # Percentage (0 = frontmost, 100 = rearmost)
        self.seat_motor_status = "idle"
        self.position_sensor_status = "ok"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.seat_position = 0
        self.seat_motor_status = "off"
        self.position_sensor_status = "unknown"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
    
    def test_move_seat_forward(self):
        """Test moving seat forward"""
        print("Testing seat forward movement")
        initial_position = self.seat_position
        
        # Simulate moving seat forward (decreasing position value)
        target_position = max(0, self.seat_position - 20)  # Move 20% forward
        self.move_seat_to_position(target_position)
        
        # Verify
        self.assertEqual(self.seat_position, target_position)
        self.assertLess(self.seat_position, initial_position)
        self.assertEqual(self.seat_motor_status, "idle")  # Motor should stop after movement
        print("Seat forward movement test passed")
    
    def test_move_seat_backward(self):
        """Test moving seat backward"""
        print("Testing seat backward movement")
        initial_position = self.seat_position
        
        # Simulate moving seat backward (increasing position value)
        target_position = min(100, self.seat_position + 20)  # Move 20% backward
        self.move_seat_to_position(target_position)
        
        # Verify
        self.assertEqual(self.seat_position, target_position)
        self.assertGreater(self.seat_position, initial_position)
        self.assertEqual(self.seat_motor_status, "idle")  # Motor should stop after movement
        print("Seat backward movement test passed")
    
    def test_position_sensor_accuracy(self):
        """Test seat position sensor accuracy"""
        print("Testing position sensor accuracy")
        # Move to specific positions and verify sensor feedback
        test_positions = [0, 25, 50, 75, 100]
        
        for position in test_positions:
            self.move_seat_to_position(position)
            # Simulate sensor reading
            reported_position = self.get_position_sensor_reading()
            
            # Verify sensor accuracy (within 2% tolerance)
            self.assertAlmostEqual(reported_position, position, delta=2)
        
        print("Position sensor accuracy test passed")
    
    def test_limit_positions(self):
        """Test seat movement limits"""
        print("Testing seat movement limits")
        # Test moving beyond forward limit
        self.move_seat_to_position(-10)  # Should clamp to 0
        self.assertEqual(self.seat_position, 0)
        
        # Test moving beyond backward limit
        self.move_seat_to_position(110)  # Should clamp to 100
        self.assertEqual(self.seat_position, 100)
        
        print("Seat movement limits test passed")
    
    def move_seat_to_position(self, target_position):
        """Helper method to move seat to target position"""
        # Clamp target position to valid range
        target_position = max(0, min(100, target_position))
        
        # Simulate motor movement
        self.seat_motor_status = "moving"
        
        # Move to target position
        self.seat_position = target_position
        
        # Motor stops after reaching target
        self.seat_motor_status = "idle"
    
    def get_position_sensor_reading(self):
        """Helper method to get position sensor reading"""
        # Simulate sensor reading with small potential error
        import random
        error = random.uniform(-1, 1)
        return max(0, min(100, self.seat_position + error))


if __name__ == '__main__':
    unittest.main()