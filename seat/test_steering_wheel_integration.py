"""
Test case for steering wheel integration with seat system
"""
import unittest
from seat.base_test import BaseSeatTest


class TestSteeringWheelIntegration(BaseSeatTest):
    """Test steering wheel integration functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for steering wheel integration test")
        self.car_speed = 0  # km/h
        self.is_driving = True  # Steering wheel controls used while driving
        self.ignition_status = "on"
        self.vehicle_status = "normal"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for steering wheel integration")
        self.seat_system = "Advanced Electric Seat System"
        self.seat_position = {
            "position": 60,
            "height": 40,
            "back_recline": 30,
            "lumbar": 5
        }
        self.heating_level = 0
        self.cooling_level = 0
        self.massage_level = 0
        self.steering_wheel_controls = {
            "left_pad": {"up": False, "down": False},
            "right_pad": {"up": False, "down": False},
            "voice_button": False,
            "mode_button": False
        }
        self.control_mapping = {
            "left_pad": "seat_position",  # Controls seat forward/backward
            "right_pad": "back_recline",   # Controls backrest recline
            "mode_button": "temperature_control"  # Toggles between heating/cooling
        }
        self.active_control = "seat_position"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.seat_position = {}
        self.heating_level = 0
        self.cooling_level = 0
        self.massage_level = 0
        self.steering_wheel_controls = {}
        self.control_mapping = {}
        self.active_control = ""
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.vehicle_status = "parked"
    
    def test_left_pad_controls_seat_position(self):
        """Test left pad controls seat position (forward/backward)"""
        print("Testing left pad controls seat position")
        # Ensure left pad controls seat position
        self.control_mapping["left_pad"] = "seat_position"
        self.active_control = "seat_position"
        
        # Test moving seat forward (left pad up)
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "up")
        self.assertLess(self.seat_position["position"], initial_position)
        
        # Test moving seat backward (left pad down)
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "down")
        self.assertGreater(self.seat_position["position"], initial_position)
        
        print("Left pad controls seat position test passed")
    
    def test_right_pad_controls_back_recline(self):
        """Test right pad controls back recline"""
        print("Testing right pad controls back recline")
        # Ensure right pad controls back recline
        self.control_mapping["right_pad"] = "back_recline"
        self.active_control = "back_recline"
        
        # Test reclining backrest (right pad up)
        initial_recline = self.seat_position["back_recline"]
        self.press_steering_wheel_button("right_pad", "up")
        self.assertGreater(self.seat_position["back_recline"], initial_recline)
        
        # Test uprighting backrest (right pad down)
        initial_recline = self.seat_position["back_recline"]
        self.press_steering_wheel_button("right_pad", "down")
        self.assertLess(self.seat_position["back_recline"], initial_recline)
        
        print("Right pad controls back recline test passed")
    
    def test_mode_button_toggles_temperature_control(self):
        """Test mode button toggles temperature control modes"""
        print("Testing mode button toggles temperature control")
        # Test initial state
        self.assertEqual(self.active_control, "seat_position")  # Default
        
        # Press mode button to switch to back recline control
        self.press_steering_wheel_button("mode_button")
        self.assertEqual(self.active_control, "back_recline")
        
        # Press mode button again to switch to temperature control
        self.press_steering_wheel_button("mode_button")
        self.assertEqual(self.active_control, "temperature_control")
        
        # Press mode button again to return to seat position control
        self.press_steering_wheel_button("mode_button")
        self.assertEqual(self.active_control, "seat_position")
        
        print("Mode button toggles temperature control test passed")
    
    def test_temperature_control_with_pads(self):
        """Test temperature control using steering wheel pads"""
        print("Testing temperature control with pads")
        # Switch to temperature control mode
        self.active_control = "temperature_control"
        
        # Test increasing temperature (left pad up = heating up)
        self.press_steering_wheel_button("left_pad", "up")
        self.assertGreater(self.heating_level, 0)
        self.assertEqual(self.cooling_level, 0)
        
        # Test decreasing temperature (right pad down = cooling down)
        self.press_steering_wheel_button("right_pad", "down")
        self.assertGreater(self.cooling_level, 0)
        # Heating should turn off when cooling is activated
        self.assertEqual(self.heating_level, 0)
        
        print("Temperature control with pads test passed")
    
    def test_long_press_functionality(self):
        """Test long press functionality for faster adjustments"""
        print("Testing long press functionality")
        # Test normal (short) press
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "up", duration=0.5)  # Short press
        position_change_short = initial_position - self.seat_position["position"]
        
        # Test long press
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "up", duration=2.0)  # Long press
        position_change_long = initial_position - self.seat_position["position"]
        
        # Long press should result in larger adjustment
        self.assertGreater(position_change_long, position_change_short)
        
        print("Long press functionality test passed")
    
    def test_simultaneous_button_presses(self):
        """Test behavior with simultaneous button presses"""
        print("Testing simultaneous button presses")
        # Press both up buttons simultaneously
        self.press_multiple_steering_wheel_buttons(
            [("left_pad", "up"), ("right_pad", "up")]
        )
        
        # Both seat position and back recline should adjust
        # (specific behavior depends on implementation)
        self.assertIsNotNone(self.seat_position)  # Position should still be valid
        
        print("Simultaneous button presses test passed")
    
    def test_button_press_while_driving(self):
        """Test button presses while driving at various speeds"""
        print("Testing button presses while driving")
        # Test at low speed
        self.car_speed = 10  # km/h
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "up")
        # Adjustment should work at low speed
        self.assertLess(self.seat_position["position"], initial_position)
        
        # Test at high speed
        self.car_speed = 100  # km/h
        initial_position = self.seat_position["position"]
        self.press_steering_wheel_button("left_pad", "up")
        # Adjustment might be limited or disabled at high speed for safety
        # In this implementation, we allow small adjustments
        self.assertLessEqual(
            initial_position - self.seat_position["position"], 
            5  # Limited adjustment at high speed
        )
        
        print("Button presses while driving test passed")
    
    def test_voice_button_integration(self):
        """Test voice button integration"""
        print("Testing voice button integration")
        # Press voice button
        self.press_steering_wheel_button("voice_button")
        
        # This should activate voice control system
        # (actual voice control functionality tested in separate test file)
        self.assertTrue(self.voice_button_pressed)
        
        print("Voice button integration test passed")
    
    def press_steering_wheel_button(self, button, direction=None, duration=0.1):
        """Helper method to simulate pressing steering wheel buttons"""
        # Set button state
        if button == "mode_button":
            self.steering_wheel_controls[button] = True
            self.handle_mode_button_press()
        elif button == "voice_button":
            self.steering_wheel_controls[button] = True
            self.voice_button_pressed = True
        elif direction:
            self.steering_wheel_controls[button][direction] = True
            self.handle_pad_press(button, direction, duration)
        
        # Simulate button release after duration
        import time
        # time.sleep(duration)  # Would be used in real system
        
        # Reset button state
        if button == "mode_button":
            self.steering_wheel_controls[button] = False
        elif button == "voice_button":
            self.steering_wheel_controls[button] = False
        elif direction:
            self.steering_wheel_controls[button][direction] = False
    
    def press_multiple_steering_wheel_buttons(self, button_list):
        """Helper method to simulate pressing multiple buttons simultaneously"""
        # Press all buttons
        for button, direction in button_list:
            if direction:
                self.steering_wheel_controls[button][direction] = True
            else:
                self.steering_wheel_controls[button] = True
        
        # Handle all presses
        for button, direction in button_list:
            if button == "mode_button":
                self.handle_mode_button_press()
            elif direction:
                self.handle_pad_press(button, direction, 0.1)
        
        # Release all buttons
        for button, direction in button_list:
            if direction:
                self.steering_wheel_controls[button][direction] = False
            else:
                self.steering_wheel_controls[button] = False
    
    def handle_pad_press(self, pad, direction, duration):
        """Helper method to handle pad presses"""
        # Determine adjustment amount based on duration
        adjustment_amount = 5 if duration < 1.0 else 10  # Larger for long press
        
        # Apply adjustment based on active control and speed
        speed_factor = 1.0 if self.car_speed < 50 else 0.5  # Limit at high speed
        adjustment_amount = int(adjustment_amount * speed_factor)
        
        # Apply adjustment
        if self.active_control == "seat_position":
            if direction == "up":
                self.seat_position["position"] = max(
                    0, 
                    self.seat_position["position"] - adjustment_amount
                )
            elif direction == "down":
                self.seat_position["position"] = min(
                    100, 
                    self.seat_position["position"] + adjustment_amount
                )
        elif self.active_control == "back_recline":
            if direction == "up":
                self.seat_position["back_recline"] = min(
                    100, 
                    self.seat_position["back_recline"] + adjustment_amount
                )
            elif direction == "down":
                self.seat_position["back_recline"] = max(
                    0, 
                    self.seat_position["back_recline"] - adjustment_amount
                )
        elif self.active_control == "temperature_control":
            if pad == "left_pad" and direction == "up":
                # Heating up
                self.heating_level = min(3, self.heating_level + 1)
                self.cooling_level = 0  # Turn off cooling
            elif pad == "right_pad" and direction == "down":
                # Cooling down
                self.cooling_level = min(3, self.cooling_level + 1)
                self.heating_level = 0  # Turn off heating
    
    def handle_mode_button_press(self):
        """Helper method to handle mode button press"""
        # Cycle through control modes
        mode_order = ["seat_position", "back_recline", "temperature_control"]
        current_index = mode_order.index(self.active_control)
        next_index = (current_index + 1) % len(mode_order)
        self.active_control = mode_order[next_index]


if __name__ == '__main__':
    unittest.main()