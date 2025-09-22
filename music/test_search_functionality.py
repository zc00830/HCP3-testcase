"""
Test case for search functionality of QQ Music in car environment
"""
import unittest
from music.base_test import BaseMusicTest


class TestSearchFunctionality(BaseMusicTest):
    """Test search functionality"""
    
    def setup_car_environment(self):
        """Set up car-specific environment for testing"""
        print("Setting up car environment for search test")
        self.car_speed = 0  # km/h
        self.is_driving = True
        # Simulate car environment constraints for search
        self.input_method = "voice + limited keyboard"
        self.driver_attention = "divided"  # Driver attention is divided while driving
    
    def setup_music_system(self):
        """Set up music system for testing"""
        print("Setting up QQ Music system for search")
        self.music_player = "QQ Music"
        self.music_database = [
            "Shape of You - Ed Sheeran",
            "Blinding Lights - The Weeknd",
            "Dance Monkey - Tones and I",
            "Rockstar - Post Malone",
            "Someone You Loved - Lewis Capaldi",
            "Believer - Imagine Dragons",
            "Senorita - Shawn Mendes & Camila Cabello",
            "Bad Guy - Billie Eilish"
        ]
        self.search_results = []
    
    def cleanup_music_system(self):
        """Clean up music system after testing"""
        print("Cleaning up QQ Music system")
        self.music_player = None
        self.music_database = []
        self.search_results = []
    
    def cleanup_car_environment(self):
        """Clean up car environment after testing"""
        print("Cleaning up car environment")
        self.car_speed = 0
        self.is_driving = False
    
    def test_text_search(self):
        """Test text-based search functionality"""
        print("Testing text search")
        # Simulate text search for "Believer"
        search_query = "Believer"
        
        # Perform search
        self.search_results = [song for song in self.music_database if search_query.lower() in song.lower()]
        
        # Verify
        self.assertGreater(len(self.search_results), 0)
        self.assertIn("Believer - Imagine Dragons", self.search_results)
        print("Text search test passed")
    
    def test_voice_search(self):
        """Test voice search functionality"""
        print("Testing voice search")
        # Simulate voice search command
        voice_command = "Play songs by Ed Sheeran"
        
        # Extract artist name from voice command
        if "by" in voice_command:
            artist_name = voice_command.split("by")[-1].strip()
        else:
            artist_name = "Ed Sheeran"  # Default fallback
        
        # Perform search
        self.search_results = [song for song in self.music_database if artist_name.lower() in song.lower()]
        
        # Verify
        self.assertGreater(len(self.search_results), 0)
        self.assertIn("Shape of You - Ed Sheeran", self.search_results)
        print("Voice search test passed")
    
    def test_search_with_special_characters(self):
        """Test search with special characters"""
        print("Testing search with special characters")
        # Add a song with special characters for testing
        self.music_database.append("Senorita - Shawn Mendes & Camila Cabello")
        
        # Search with special characters
        search_query = "Senorita"
        self.search_results = [song for song in self.music_database if search_query.lower() in song.lower()]
        
        # Verify
        self.assertGreater(len(self.search_results), 0)
        self.assertIn("Senorita - Shawn Mendes & Camila Cabello", self.search_results)
        print("Search with special characters test passed")
    
    def test_empty_search(self):
        """Test behavior when search returns no results"""
        print("Testing empty search results")
        # Search for something that doesn't exist
        search_query = "NonexistentSong123"
        self.search_results = [song for song in self.music_database if search_query.lower() in song.lower()]
        
        # Verify
        self.assertEqual(len(self.search_results), 0)
        print("Empty search results test passed")


if __name__ == '__main__':
    unittest.main()