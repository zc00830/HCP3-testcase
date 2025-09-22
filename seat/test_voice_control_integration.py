"""
Test case for voice control integration with seat system
"""
import unittest
from seat.base_test import BaseSeatTest


class TestVoiceControlIntegration(BaseSeatTest):
    """Test voice control integration functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for voice control test")
        self.car_speed = 0  # km/h
        self.is_driving = True  # Voice control can be used while driving
        self.ignition_status = "on"
        self.vehicle_status = "normal"
        self.voice_assistant_status = "ready"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for voice control")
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
        self.voice_control_enabled = True
        self.last_voice_command = ""
        self.voice_command_status = "ready"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.seat_position = {}
        self.heating_level = 0
        self.cooling_level = 0
        self.massage_level = 0
        self.voice_control_enabled = False
        self.last_voice_command = ""
        self.voice_command_status = "inactive"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.vehicle_status = "parked"
        self.voice_assistant_status = "inactive"
    
    def test_voice_control_seat_position(self):
        """Test voice control for seat position adjustment"""
        print("Testing voice control for seat position")
        # Test moving seat forward
        command = "Move seat forward"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertLess(self.seat_position["position"], 60)  # Should have moved forward
        
        # Test moving seat backward
        initial_position = self.seat_position["position"]
        command = "Move seat back"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.seat_position["position"], initial_position)
        
        print("Voice control seat position test passed")
    
    def test_voice_control_seat_height(self):
        """Test voice control for seat height adjustment"""
        print("Testing voice control for seat height")
        # Test raising seat
        command = "Raise seat"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.seat_position["height"], 40)  # Should have raised
        
        # Test lowering seat
        initial_height = self.seat_position["height"]
        command = "Lower seat"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertLess(self.seat_position["height"], initial_height)
        
        print("Voice control seat height test passed")
    
    def test_voice_control_back_recline(self):
        """Test voice control for back recline adjustment"""
        print("Testing voice control for back recline")
        # Test reclining back
        command = "Recline backrest"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.seat_position["back_recline"], 30)  # Should have reclined
        
        # Test upright back
        initial_recline = self.seat_position["back_recline"]
        command = "Make backrest upright"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertLess(self.seat_position["back_recline"], initial_recline)
        
        print("Voice control back recline test passed")
    
    def test_voice_control_temperature_settings(self):
        """Test voice control for seat heating/cooling"""
        print("Testing voice control for temperature settings")
        # Test enabling seat heating
        command = "Turn on seat heating"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.heating_level, 0)
        
        # Test enabling seat cooling
        command = "Turn on seat cooling"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.cooling_level, 0)
        
        print("Voice control temperature settings test passed")
    
    def test_voice_control_massage_settings(self):
        """Test voice control for seat massage"""
        print("Testing voice control for massage settings")
        # Test when vehicle is parked (massage should work)
        self.is_driving = False
        
        # Test enabling massage
        command = "Start seat massage"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertGreater(self.massage_level, 0)
        
        # Test stopping massage
        command = "Stop seat massage"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertEqual(self.massage_level, 0)
        
        print("Voice control massage settings test passed")
    
    def test_voice_control_massage_while_driving(self):
        """Test voice control for massage while driving (should be restricted)"""
        print("Testing voice control for massage while driving")
        # Test when vehicle is driving (massage should be restricted)
        self.is_driving = True
        
        # Test attempting to enable massage while driving
        command = "Start seat massage"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        # Massage should not be enabled while driving
        self.assertEqual(self.massage_level, 0)
        self.assertEqual(self.voice_command_status, "restricted")
        
        print("Voice control massage restriction while driving test passed")
    
    def test_voice_control_with_invalid_commands(self):
        """Test voice control with invalid or unrecognized commands"""
        print("Testing voice control with invalid commands")
        # Test unrecognized command
        command = "Make seat fly"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        self.assertEqual(self.voice_command_status, "unrecognized")
        
        # Test partially recognized command
        command = "Move seat up"  # Ambiguous - up could mean height or position
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        # System should ask for clarification or make best guess
        self.assertEqual(self.voice_command_status, "clarification_needed")
        
        print("Voice control invalid commands test passed")
    
    def test_voice_control_disabled_state(self):
        """Test voice control when disabled"""
        print("Testing voice control when disabled")
        # Disable voice control
        self.voice_control_enabled = False
        
        # Test voice command when disabled
        command = "Move seat forward"
        self.process_voice_command(command)
        self.assertEqual(self.last_voice_command, command)
        # Command should be ignored when voice control is disabled
        self.assertEqual(self.voice_command_status, "disabled")
        
        print("Voice control disabled state test passed")
    
    def process_voice_command(self, command):
        """Helper method to process voice commands"""
        self.last_voice_command = command
        self.voice_command_status = "processing"
        
        # Check if voice control is enabled
        if not self.voice_control_enabled:
            self.voice_command_status = "disabled"
            return
        
        # Process command based on content
        command_lower = command.lower()
        
        # Position commands
        if "move seat forward" in command_lower:
            self.seat_position["position"] = max(0, self.seat_position["position"] - 10)
            self.voice_command_status = "executed"
        elif "move seat back" in command_lower:
            self.seat_position["position"] = min(100, self.seat_position["position"] + 10)
            self.voice_command_status = "executed"
        
        # Height commands
        elif "raise seat" in command_lower:
            self.seat_position["height"] = min(100, self.seat_position["height"] + 10)
            self.voice_command_status = "executed"
        elif "lower seat" in command_lower:
            self.seat_position["height"] = max(0, self.seat_position["height"] - 10)
            self.voice_command_status = "executed"
        
        # Recline commands
        elif "recline backrest" in command_lower:
            self.seat_position["back_recline"] = min(100, self.seat_position["back_recline"] + 10)
            self.voice_command_status = "executed"
        elif "make backrest upright" in command_lower:
            self.seat_position["back_recline"] = max(0, self.seat_position["back_recline"] - 10)
            self.voice_command_status = "executed"
        
        # Heating/Cooling commands
        elif "turn on seat heating" in command_lower:
            self.heating_level = 2  # Medium level
            self.voice_command_status = "executed"
        elif "turn on seat cooling" in command_lower:
            self.cooling_level = 2  # Medium level
            self.voice_command_status = "executed"
        
        # Massage commands (restricted while driving)
        elif "start seat massage" in command_lower:
            if self.is_driving:
                self.voice_command_status = "restricted"
            else:
                self.massage_level = 2  # Medium level
                self.voice_command_status = "executed"
        elif "stop seat massage" in command_lower:
            self.massage_level = 0
            self.voice_command_status = "executed"
        
        # Unrecognized commands
        else:
            # Check if partially recognized
            if any(word in command_lower for word in ["seat", "back", "heat", "cool", "massage"]):
                self.voice_command_status = "clarification_needed"
            else:
                self.voice_command_status = "unrecognized"


if __name__ == '__main__':
    unittest.main()