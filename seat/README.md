# Seat Test Cases for Car Environment

This directory contains test cases for seat functionality specifically designed for in-car use.

## Test Cases Included

1. **test_seat_position_adjustment.py** - Tests manual seat position adjustment (forward/backward)
2. **test_seat_height_adjustment.py** - Tests seat height adjustment functionality
3. **test_seat_back_recline.py** - Tests seat back recline adjustment
4. **test_lumbar_support.py** - Tests lumbar support adjustment
5. **test_seat_heating.py** - Tests seat heating functionality
6. **test_seat_cooling.py** - Tests seat cooling functionality
7. **test_seat_massage.py** - Tests seat massage functionality
8. **test_memory_position_settings.py** - Tests memory position settings and recall
9. **test_automatic_seat_adjustment.py** - Tests automatic seat adjustment based on driver profile
10. **test_seat_belt_integration.py** - Tests seat belt integration and movement restrictions
11. **test_occupancy_detection.py** - Tests seat occupancy and child seat detection
12. **test_seat_belt_warning.py** - Tests seat belt warning functionality
13. **test_seat_fold_recline.py** - Tests seat fold/recline for passenger access
14. **test_power_failure_handling.py** - Tests seat behavior during power failures
15. **test_overload_protection.py** - Tests motor overload protection
16. **test_voice_control_integration.py** - Tests voice control integration
17. **test_steering_wheel_integration.py** - Tests steering wheel button integration

## Key Car-Specific Considerations

- **Driver Safety**: Tests ensure minimal driver distraction
- **Driving State Awareness**: Different behaviors when vehicle is parked vs. driving
- **Seat Belt Integration**: Proper handling of seat movement restrictions when belt is fastened
- **Power Management**: Handling of power failures and low voltage conditions
- **Safety Systems**: Integration with occupancy detection and warning systems
- **Voice Control**: Hands-free operation for common adjustments
- **Steering Wheel Controls**: Integration with multi-function steering wheel buttons

## Running Tests

To run all tests:
```bash
python -m unittest discover seat
```

To run a specific test:
```bash
python -m unittest seat.test_seat_position_adjustment
```