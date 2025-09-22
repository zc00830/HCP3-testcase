# QQ Music Test Cases for Car Environment

This directory contains test cases for QQ Music functionality specifically designed for in-car use.

## Test Cases Included

1. **test_basic_playback.py** - Tests basic play, pause, stop functionality with car-specific controls
2. **test_song_selection.py** - Tests song selection and navigation within car UI constraints
3. **test_playlist_management.py** - Tests playlist creation, editing, and playback in car environment
4. **test_search_functionality.py** - Tests text and voice search functionality optimized for driving
5. **test_network_connectivity.py** - Tests handling of network changes and streaming quality adaptation
6. **test_bluetooth_connectivity.py** - Tests Bluetooth device pairing and connection management
7. **test_interruption_handling.py** - Tests music behavior during phone calls, navigation, and voice assistant interactions
8. **test_volume_control.py** - Tests volume control through various car interfaces
9. **test_offline_mode.py** - Tests offline playback and availability indication
10. **test_user_authentication.py** - Tests login/logout and account switching for shared vehicles
11. **test_audio_quality_settings.py** - Tests audio quality settings and equalizer presets optimized for car acoustics
12. **test_memory_state_preservation.py** - Tests preservation of playback state through vehicle power cycles

## Key Car-Specific Considerations

- **Driver Safety**: Tests ensure minimal driver distraction
- **Voice Control**: Emphasis on voice commands for common operations
- **Interruption Handling**: Proper handling of phone calls and navigation instructions
- **Network Management**: Adaptation to changing network conditions
- **State Preservation**: Maintaining playback state through power cycles
- **UI Constraints**: Testing with limited input methods and screen space

## Running Tests

To run all tests:
```bash
python -m unittest discover music
```

To run a specific test:
```bash
python -m unittest music.test_basic_playback
```