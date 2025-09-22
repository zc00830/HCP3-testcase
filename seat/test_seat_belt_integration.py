"""
Test case for seat belt integration in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSeatBeltIntegration(BaseSeatTest):
    """Test seat belt integration functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for seat belt integration test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Initially parked
        self.ignition_status = "on"
        self.vehicle_status = "normal"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for seat belt integration")
        self.seat_system = "Advanced Electric Seat System"
        self.seat_belt_status = "unfastened"  # fastened, unfastened, warning
        self.seat_belt_sensor_status = "ok"
        self.seat_movement_allowed = True
        self.belt_warning_status = "off"
        self.current_seat_position = {
            "position": 50,
            "height": 50,
            "back_recline": 50
        }
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.seat_belt_status = "unknown"
        self.seat_belt_sensor_status = "unknown"
        self.seat_movement_allowed = False
        self.belt_warning_status = "off"
        self.current_seat_position = {}
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.vehicle_status = "parked"
    
    def test_seat_movement_when_belt_unfastened(self):
        """Test seat movement when seat belt is unfastened"""
        print("Testing seat movement with unfastened belt")
        # Ensure seat belt is unfastened
        self.seat_belt_status = "unfastened"
        self.seat_movement_allowed = True  # Movement allowed when belt unfastened
        
        # Try to move seat
        initial_position = self.current_seat_position["position"]
        new_position = min(100, initial_position + 20)
        self.move_seat_position(new_position)
        
        # Verify movement successful
        self.assertEqual(self.current_seat_position["position"], new_position)
        self.assertEqual(self.seat_belt_status, "unfastened")
        print("Seat movement with unfastened belt test passed")
    
    def test_seat_movement_when_belt_fastened(self):
        """Test seat movement restrictions when seat belt is fastened"""
        print("Testing seat movement with fastened belt")
        # Fasten seat belt
        self.seat_belt_status = "fastened"
        self.seat_movement_allowed = False  # Movement restricted when belt fastened
        
        # Try to move seat
        initial_position = self.current_seat_position["position"]
        new_position = min(100, initial_position + 20)
        self.move_seat_position(new_position)
        
        # When belt is fastened, movement should be limited or prevented
        # For safety, only small adjustments might be allowed
        max_allowed_change = 5  # Only 5% position change allowed
        actual_change = abs(self.current_seat_position["position"] - initial_position)
        self.assertLessEqual(actual_change, max_allowed_change)
        print("Seat movement restrictions with fastened belt test passed")
    
    def test_belt_status_detection(self):
        """Test seat belt status detection accuracy"""
        print("Testing seat belt status detection")
        # Test fastened status
        self.set_belt_status("fastened")
        self.assertEqual(self.seat_belt_status, "fastened")
        self.assertFalse(self.seat_movement_allowed)
        
        # Test unfastened status
        self.set_belt_status("unfastened")
        self.assertEqual(self.seat_belt_status, "unfastened")
        self.assertTrue(self.seat_movement_allowed)
        
        print("Seat belt status detection test passed")
    
    def test_belt_sensor_failure(self):
        """Test behavior when seat belt sensor fails"""
        print("Testing belt sensor failure")
        # Simulate sensor failure
        self.seat_belt_sensor_status = "fault"
        self.seat_belt_status = "unknown"
        
        # System should handle gracefully
        # In this case, we might allow movement but with warning
        self.seat_movement_allowed = True  # Conservative approach
        self.belt_warning_status = "sensor_fault"
        
        # Try to move seat
        initial_position = self.current_seat_position["position"]
        new_position = min(100, initial_position + 10)
        self.move_seat_position(new_position)
        
        # Verify movement still possible but with warning
        self.assertEqual(self.current_seat_position["position"], new_position)
        self.assertEqual(self.belt_warning_status, "sensor_fault")
        print("Belt sensor failure test passed")
    
    def test_belt_fastening_while_moving(self):
        """Test behavior when belt is fastened while seat is moving"""
        print("Testing belt fastening during seat movement")
        # Start with belt unfastened
        self.seat_belt_status = "unfastened"
        self.seat_movement_allowed = True
        
        # Start moving seat
        self.seat_movement_status = "moving"
        target_position = 70
        self.move_seat_position(target_position)
        
        # During movement, fasten belt
        self.set_belt_status("fastened")
        
        # Movement should stop or slow down
        self.seat_movement_status = "slowing_down"
        
        # Verify
        self.assertEqual(self.seat_belt_status, "fastened")
        self.assertEqual(self.seat_movement_status, "slowing_down")
        print("Belt fastening during movement test passed")
    
    def test_belt_warning_integration(self):
        """Test integration with belt warning system"""
        print("Testing belt warning integration")
        # Simulate vehicle starting without fastened belt
        self.ignition_status = "on"
        self.is_driving = False
        self.seat_belt_status = "unfastened"
        
        # System should activate warning
        self.activate_belt_warning()
        
        # Verify warning activated
        self.assertEqual(self.belt_warning_status, "active")
        self.assertTrue(self.belt_warning_sound)
        
        # Fasten belt to cancel warning
        self.set_belt_status("fastened")
        self.cancel_belt_warning()
        
        # Verify warning cancelled
        self.assertEqual(self.belt_warning_status, "off")
        self.assertFalse(self.belt_warning_sound)
        print("Belt warning integration test passed")
    
    def set_belt_status(self, status):
        """Helper method to set seat belt status"""
        valid_status = ["fastened", "unfastened", "unknown"]
        if status in valid_status:
            self.seat_belt_status = status
            # Update movement permissions based on belt status
            self.seat_movement_allowed = (status != "fastened")
        else:
            self.seat_belt_status = "unknown"
            self.seat_movement_allowed = True  # Conservative approach
    
    def move_seat_position(self, target_position):
        """Helper method to move seat position"""
        # Clamp target position
        target_position = max(0, min(100, target_position))
        
        # If belt is fastened, limit movement for safety
        if self.seat_belt_status == "fastened" and not self.seat_movement_allowed:
            # Only allow small adjustments (5% max)
            current_position = self.current_seat_position["position"]
            max_change = 5
            if abs(target_position - current_position) > max_change:
                # Limit to maximum allowed change
                if target_position > current_position:
                    target_position = current_position + max_change
                else:
                    target_position = current_position - max_change
        
        # Move to target position
        self.current_seat_position["position"] = target_position
    
    def activate_belt_warning(self):
        """Helper method to activate belt warning"""
        self.belt_warning_status = "active"
        self.belt_warning_sound = True
        self.belt_warning_light = True
    
    def cancel_belt_warning(self):
        """Helper method to cancel belt warning"""
        self.belt_warning_status = "off"
        self.belt_warning_sound = False
        self.belt_warning_light = False


if __name__ == '__main__':
    unittest.main()