"""
Test case for memory position settings in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestMemoryPositionSettings(BaseSeatTest):
    """Test memory position settings functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for memory position test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Memory settings typically done when parked
        self.ignition_status = "on"
        self.driver_profiles = ["Driver1", "Driver2", "Guest"]
        self.current_driver = "Driver1"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for memory positions")
        self.seat_system = "Advanced Electric Seat System"
        self.current_seat_position = {
            "position": 60,
            "height": 40,
            "back_recline": 30,
            "lumbar": 5
        }
        self.memory_positions = {
            "Driver1": {
                "1": {"position": 60, "height": 40, "back_recline": 30, "lumbar": 5},
                "2": {"position": 70, "height": 50, "back_recline": 40, "lumbar": 7}
            },
            "Driver2": {
                "1": {"position": 40, "height": 30, "back_recline": 20, "lumbar": 3},
                "2": {"position": 50, "height": 40, "back_recline": 30, "lumbar": 5}
            }
        }
        self.memory_status = "ready"
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.current_seat_position = {}
        self.memory_positions = {}
        self.memory_status = "inactive"
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.current_driver = None
    
    def test_save_memory_position(self):
        """Test saving seat position to memory"""
        print("Testing save memory position")
        # Current seat position
        current_position = self.current_seat_position.copy()
        
        # Save to memory slot 3 for Driver1
        memory_slot = "3"
        self.save_memory_position(self.current_driver, memory_slot, current_position)
        
        # Verify position saved
        self.assertIn(memory_slot, self.memory_positions[self.current_driver])
        self.assertEqual(
            self.memory_positions[self.current_driver][memory_slot],
            current_position
        )
        print("Save memory position test passed")
    
    def test_recall_memory_position(self):
        """Test recalling seat position from memory"""
        print("Testing recall memory position")
        # Save current position first
        initial_position = self.current_seat_position.copy()
        self.save_memory_position(self.current_driver, "3", initial_position)
        
        # Change current position
        self.current_seat_position = {
            "position": 80,
            "height": 60,
            "back_recline": 50,
            "lumbar": 8
        }
        
        # Recall saved position
        recalled_position = self.recall_memory_position(self.current_driver, "3")
        
        # Verify position recalled correctly
        self.assertEqual(recalled_position, initial_position)
        self.assertEqual(self.current_seat_position, initial_position)
        print("Recall memory position test passed")
    
    def test_multiple_driver_profiles(self):
        """Test memory positions for multiple drivers"""
        print("Testing multiple driver profiles")
        # Test Driver1 positions
        driver1_pos1 = self.recall_memory_position("Driver1", "1")
        self.assertEqual(driver1_pos1["position"], 60)
        
        # Test Driver2 positions
        driver2_pos1 = self.recall_memory_position("Driver2", "1")
        self.assertEqual(driver2_pos1["position"], 40)
        
        # Verify positions are different for different drivers
        self.assertNotEqual(driver1_pos1["position"], driver2_pos1["position"])
        print("Multiple driver profiles test passed")
    
    def test_memory_position_limits(self):
        """Test memory position limits"""
        print("Testing memory position limits")
        # Test invalid memory slot
        with self.assertRaises(ValueError):
            self.save_memory_position(self.current_driver, "0", self.current_seat_position)
        
        # Test valid memory slots (1-4)
        for slot in ["1", "2", "3", "4"]:
            self.save_memory_position(self.current_driver, slot, self.current_seat_position)
            self.assertIn(slot, self.memory_positions[self.current_driver])
        
        # Test invalid slot
        with self.assertRaises(ValueError):
            self.save_memory_position(self.current_driver, "5", self.current_seat_position)
        
        print("Memory position limits test passed")
    
    def test_automatic_position_adjustment(self):
        """Test automatic seat adjustment based on driver profile"""
        print("Testing automatic position adjustment")
        # Simulate driver entering vehicle
        new_driver = "Driver2"
        
        # System should automatically adjust seat for this driver
        driver_position = self.get_driver_preferred_position(new_driver)
        self.apply_seat_position(driver_position)
        
        # Verify seat adjusted to driver's preferred position
        self.assertEqual(self.current_seat_position["position"], 40)
        self.assertEqual(self.current_driver, new_driver)
        print("Automatic position adjustment test passed")
    
    def test_memory_position_accuracy(self):
        """Test accuracy of memory position recall"""
        print("Testing memory position accuracy")
        # Save precise position
        precise_position = {
            "position": 55.5,
            "height": 35.2,
            "back_recline": 25.8,
            "lumbar": 6.3
        }
        self.save_memory_position(self.current_driver, "4", precise_position)
        
        # Recall position
        recalled_position = self.recall_memory_position(self.current_driver, "4")
        
        # Verify accuracy (within 0.1% tolerance)
        for key in precise_position:
            self.assertAlmostEqual(
                recalled_position[key],
                precise_position[key],
                delta=0.1
            )
        print("Memory position accuracy test passed")
    
    def save_memory_position(self, driver, slot, position):
        """Helper method to save seat position to memory"""
        # Validate slot number
        if slot not in ["1", "2", "3", "4"]:
            raise ValueError("Invalid memory slot. Valid slots are 1-4.")
        
        # Initialize driver in memory if not present
        if driver not in self.memory_positions:
            self.memory_positions[driver] = {}
        
        # Save position
        self.memory_positions[driver][slot] = position.copy()
        self.memory_status = "saved"
    
    def recall_memory_position(self, driver, slot):
        """Helper method to recall seat position from memory"""
        # Check if driver and slot exist
        if driver in self.memory_positions and slot in self.memory_positions[driver]:
            recalled_position = self.memory_positions[driver][slot].copy()
            self.current_seat_position = recalled_position
            self.memory_status = "recalled"
            return recalled_position
        else:
            self.memory_status = "error"
            return None
    
    def get_driver_preferred_position(self, driver):
        """Helper method to get driver's preferred position"""
        # For this test, return position 1 as preferred
        if driver in self.memory_positions and "1" in self.memory_positions[driver]:
            return self.memory_positions[driver]["1"].copy()
        else:
            # Return default position if not found
            return {"position": 50, "height": 50, "back_recline": 50, "lumbar": 5}
    
    def apply_seat_position(self, position):
        """Helper method to apply seat position"""
        self.current_seat_position = position.copy()
        self.current_driver = self.current_driver  # Maintain current driver


if __name__ == '__main__':
    unittest.main()