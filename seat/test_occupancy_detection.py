"""
Test case for occupancy detection in car environment
"""
import unittest
from seat.base_test import BaseSeatTest


class TestOccupancyDetection(BaseSeatTest):
    """Test seat occupancy detection functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for occupancy detection test")
        self.car_speed = 0  # km/h
        self.is_driving = False  # Can test occupancy while parked or driving
        self.ignition_status = "on"
        self.vehicle_occupancy_status = "unknown"
    
    def setup_seat_system(self):
        """Set up seat system for testing"""
        print("Setting up seat system for occupancy detection")
        self.seat_system = "Advanced Electric Seat System"
        self.occupancy_status = "unoccupied"  # unoccupied, occupied, child_seat
        self.occupancy_sensor_status = "ok"
        self.weight_detected = 0  # kg
        self.pressure_distribution = []  # Array of pressure points
        self.child_seat_detected = False
        self.occupancy_confidence = 0  # 0-100%
    
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        print("Cleaning up seat system")
        self.seat_system = None
        self.occupancy_status = "unknown"
        self.occupancy_sensor_status = "unknown"
        self.weight_detected = 0
        self.pressure_distribution = []
        self.child_seat_detected = False
        self.occupancy_confidence = 0
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
        self.ignition_status = "off"
        self.vehicle_occupancy_status = "unknown"
    
    def test_adult_occupancy_detection(self):
        """Test adult occupancy detection"""
        print("Testing adult occupancy detection")
        # Simulate adult sitting (70kg)
        self.simulate_occupancy(70, "adult")
        
        # Verify occupancy detected
        self.assertEqual(self.occupancy_status, "occupied")
        self.assertEqual(self.weight_detected, 70)
        self.assertGreater(self.occupancy_confidence, 90)
        self.assertFalse(self.child_seat_detected)
        print("Adult occupancy detection test passed")
    
    def test_child_occupancy_detection(self):
        """Test child occupancy detection"""
        print("Testing child occupancy detection")
        # Simulate child sitting (25kg)
        self.simulate_occupancy(25, "child")
        
        # Verify occupancy detected
        self.assertEqual(self.occupancy_status, "occupied")
        self.assertEqual(self.weight_detected, 25)
        self.assertGreater(self.occupancy_confidence, 85)
        print("Child occupancy detection test passed")
    
    def test_child_seat_detection(self):
        """Test child seat detection"""
        print("Testing child seat detection")
        # Simulate child seat presence
        self.simulate_occupancy(15, "child_seat")
        
        # Verify child seat detected
        self.assertEqual(self.occupancy_status, "child_seat")
        self.assertEqual(self.weight_detected, 15)
        self.assertTrue(self.child_seat_detected)
        self.assertGreater(self.occupancy_confidence, 95)
        print("Child seat detection test passed")
    
    def test_unoccupied_seat_detection(self):
        """Test unoccupied seat detection"""
        print("Testing unoccupied seat detection")
        # Simulate no occupancy
        self.simulate_occupancy(0, "none")
        
        # Verify seat is unoccupied
        self.assertEqual(self.occupancy_status, "unoccupied")
        self.assertEqual(self.weight_detected, 0)
        self.assertFalse(self.child_seat_detected)
        self.assertGreater(self.occupancy_confidence, 95)
        print("Unoccupied seat detection test passed")
    
    def test_occupancy_sensor_failure(self):
        """Test behavior when occupancy sensor fails"""
        print("Testing occupancy sensor failure")
        # Simulate sensor failure
        self.occupancy_sensor_status = "fault"
        
        # System should handle gracefully
        self.occupancy_status = "unknown"
        self.occupancy_confidence = 0
        
        # Try to detect occupancy
        self.simulate_occupancy(70, "adult")
        
        # With failed sensor, detection may be unreliable
        self.assertEqual(self.occupancy_sensor_status, "fault")
        self.assertEqual(self.occupancy_status, "unknown")  # Cannot determine reliably
        print("Occupancy sensor failure test passed")
    
    def test_pressure_distribution_analysis(self):
        """Test pressure distribution analysis for occupancy type"""
        print("Testing pressure distribution analysis")
        # Test adult pressure distribution pattern
        adult_pattern = [20, 25, 30, 25, 20]  # Even distribution typical for adults
        self.analyze_pressure_distribution(adult_pattern)
        self.assertFalse(self.child_seat_detected)
        
        # Test child seat pressure distribution pattern
        child_seat_pattern = [5, 10, 5, 40, 50]  # Concentrated pressure typical for child seats
        self.analyze_pressure_distribution(child_seat_pattern)
        self.assertTrue(self.child_seat_detected)
        
        print("Pressure distribution analysis test passed")
    
    def test_occupancy_detection_while_driving(self):
        """Test occupancy detection while vehicle is in motion"""
        print("Testing occupancy detection while driving")
        # Simulate driving
        self.is_driving = True
        self.car_speed = 60  # km/h
        
        # Occupancy should still be detectable while driving
        self.simulate_occupancy(70, "adult")
        
        # Verify detection works while driving
        self.assertEqual(self.occupancy_status, "occupied")
        self.assertEqual(self.weight_detected, 70)
        print("Occupancy detection while driving test passed")
    
    def simulate_occupancy(self, weight, type):
        """Helper method to simulate occupancy"""
        self.weight_detected = weight
        
        # Set occupancy status based on weight and type
        if type == "none" or weight == 0:
            self.occupancy_status = "unoccupied"
            self.child_seat_detected = False
            self.occupancy_confidence = 98
        elif type == "child_seat":
            self.occupancy_status = "child_seat"
            self.child_seat_detected = True
            self.occupancy_confidence = 96
        elif weight < 40:  # Assume child if under 40kg
            self.occupancy_status = "occupied"
            self.child_seat_detected = False
            self.occupancy_confidence = 87
        else:  # Adult
            self.occupancy_status = "occupied"
            self.child_seat_detected = False
            self.occupancy_confidence = 92
        
        # Generate pressure distribution based on type
        if type == "adult":
            self.pressure_distribution = [15, 20, 25, 20, 15]  # Even distribution
        elif type == "child":
            self.pressure_distribution = [10, 15, 20, 15, 10]  # Smaller distribution
        elif type == "child_seat":
            self.pressure_distribution = [5, 10, 5, 40, 50]  # Concentrated pressure
        else:
            self.pressure_distribution = [0, 0, 0, 0, 0]  # No pressure
    
    def analyze_pressure_distribution(self, distribution):
        """Helper method to analyze pressure distribution"""
        self.pressure_distribution = distribution
        
        # Simple analysis: if pressure is concentrated in specific areas,
        # it might indicate a child seat
        total_pressure = sum(distribution)
        if total_pressure > 0:
            # Check for concentrated pressure pattern (indicative of child seat)
            max_pressure = max(distribution)
            concentration = max_pressure / total_pressure
            
            if concentration > 0.6 and max_pressure > 30:
                self.child_seat_detected = True
                self.occupancy_status = "child_seat"
                self.occupancy_confidence = 95
            else:
                self.child_seat_detected = False
                self.occupancy_status = "occupied"
                self.occupancy_confidence = 90
        else:
            self.child_seat_detected = False
            self.occupancy_status = "unoccupied"
            self.occupancy_confidence = 98


if __name__ == '__main__':
    unittest.main()