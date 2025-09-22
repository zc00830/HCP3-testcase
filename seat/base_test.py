"""
Base test class for seat tests in car environment
"""
import unittest
from abc import ABC, abstractmethod


class BaseSeatTest(unittest.TestCase, ABC):
    """Base class for all seat-related tests"""
    
    def setUp(self):
        """Set up test environment before each test"""
        self.test_name = self._testMethodName
        print(f"Setting up test: {self.test_name}")
        self.setup_car_environment()
        self.setup_seat_system()
    
    def tearDown(self):
        """Clean up after each test"""
        print(f"Tearing down test: {self.test_name}")
        self.cleanup_seat_system()
        self.cleanup_car_environment()
    
    @abstractmethod
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        pass
    
    @abstractmethod
    def setup_seat_system(self):
        """Set up seat system for testing"""
        pass
    
    @abstractmethod
    def cleanup_seat_system(self):
        """Clean up seat system after testing"""
        pass
    
    @abstractmethod
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        pass