"""
Base test class for QQ Music tests in car environment
"""
import unittest
from abc import ABC, abstractmethod


class BaseMusicTest(unittest.TestCase, ABC):
    """Base class for all music-related tests"""
    
    def setUp(self):
        """Set up test environment before each test"""
        self.test_name = self._testMethodName
        print(f"Setting up test: {self.test_name}")
        self.setup_car_environment()
        self.setup_music_system()
    
    def tearDown(self):
        """Clean up after each test"""
        print(f"Tearing down test: {self.test_name}")
        self.cleanup_music_system()
        self.cleanup_car_environment()
    
    @abstractmethod
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        pass
    
    @abstractmethod
    def setup_music_system(self):
        """Set up music system for testing"""
        pass
    
    @abstractmethod
    def cleanup_music_system(self):
        """Clean up music system after testing"""
        pass
    
    @abstractmethod
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        pass