import math
from poi import POI
from visitor import Visitor, Visit
from poi_type import POIType, POITypeManager
from map import Map
from poi_system import POISystem
from config_loader import ConfigLoader


def test_poi():
    print("Testing POI class...")
    
    poi = POI("poi_1", "Test Museum", 100, 200, "museum", {"entry_fee": 15})
    assert poi.poi_id == "poi_1"
    assert poi.name == "Test Museum"
    assert poi.x == 100
    assert poi.y == 200
    assert poi.poi_type == "museum"
    assert poi.attributes == {"entry_fee": 15}
    
    distance = poi.distance_to(110, 210)
    expected = math.sqrt(10**2 + 10**2)  # sqrt(200)
    assert abs(distance - expected) < 1e-9
    
    data = poi._data
    assert isinstance(data, tuple)
    
    print("  ✓ POI class tests passed")


def test_visitor():
    print("Testing Visitor class...")
    
    visitor = Visitor("visitor_1", "John Doe", "USA")
    assert visitor.visitor_id == "visitor_1"
    assert visitor.name == "John Doe"
    assert visitor.nationality == "USA"
    assert len(visitor.get_visits()) == 0
    
    visitor.add_visit("poi_1", "15/01/2024", 8)
    visitor.add_visit("poi_2", "16/01/2024", 7)
    visitor.add_visit("poi_1", "20/01/2024", 9)  # Repeat visit
    
    visits = visitor.get_visits()
    assert len(visits) == 3
    assert visitor.get_unique_poi_count() == 2  # Only unique POIs
    
    print("  ✓ Visitor class tests passed")


def test_poi_type():
    """Test POI type management."""
    print("Testing POI type management...")
    
    # Test POI type
    poi_type = POIType("museum", ["entry_fee", "exhibition_type"])
    assert poi_type.type_name == "museum"
    assert "entry_fee" in poi_type.required_attributes
    assert "exhibition_type" in poi_type.required_attributes
    
    # Test validation
    valid_attrs = {"entry_fee": 15, "exhibition_type": "art"}
    invalid_attrs = {"entry_fee": 15}  # Missing exhibition_type
    
    assert len(poi_type.validate_attributes(valid_attrs)) == 0
    assert len(poi_type.validate_attributes(invalid_attrs)) == 1
    
    # Test POI type manager
    manager = POITypeManager()
    manager.add_type("museum", ["entry_fee"])
    manager.add_type("restaurant", ["cuisine_type"])
    
    assert len(manager) == 2
    assert "museum" in manager
    assert "restaurant" in manager
    
    print("  ✓ POI type management tests passed")


def test_map():
    """Test Map class."""
    print("Testing Map class...")
    
    map_obj = Map()
    
    # Add POIs
    poi1_id = map_obj.add_poi("Museum A", 100, 200, "museum", {"entry_fee": 15})
    poi2_id = map_obj.add_poi("Museum B", 110, 210, "museum", {"entry_fee": 20})
    poi3_id = map_obj.add_poi("Restaurant", 300, 400, "restaurant", {"cuisine_type": "italian"})
    
    assert len(map_obj) == 3
    assert poi1_id == "poi_1"
    assert poi2_id == "poi_2"
    assert poi3_id == "poi_3"
    
    # Test retrieval
    poi1 = map_obj.get_poi("poi_1")
    assert poi1.name == "Museum A"
    
    # Test queries
    museums = map_obj.get_pois_by_type("museum")
    assert len(museums) == 2
    
    # Test minimum distance
    poi1, poi2, distance = map_obj.find_minimum_distance_pair()
    expected_distance = math.sqrt(10**2 + 10**2)  # sqrt(200)
    assert abs(distance - expected_distance) < 1e-9
    
    # Test within radius
    nearby = map_obj.find_pois_within_radius(105, 205, 20)
    assert len(nearby) == 2  # Both museums should be nearby
    
    print("  ✓ Map class tests passed")


def test_poi_system():
    """Test POI System integration."""
    print("Testing POI System...")
    
    system = POISystem()
    
    # Add POI types
    system.add_poi_type("museum", ["entry_fee"])
    system.add_poi_type("restaurant", ["cuisine_type"])
    
    # Add POIs
    poi1_id = system.add_poi("Museum A", 100, 200, "museum", {"entry_fee": 15})
    poi2_id = system.add_poi("Restaurant B", 300, 400, "restaurant", {"cuisine_type": "italian"})
    
    # Add visitors
    visitor1_id = system.add_visitor("Alice", "USA")
    visitor2_id = system.add_visitor("Bob", "Canada")
    
    # Add visits
    system.add_visit(visitor1_id, poi1_id, "15/01/2024", 8)
    system.add_visit(visitor1_id, poi2_id, "16/01/2024", 7)
    system.add_visit(visitor2_id, poi1_id, "20/01/2024", 9)
    
    # Test queries
    museums = system.list_pois_by_type("museum")
    assert len(museums) == 1
    
    poi_counts = system.get_poi_count_by_type()
    assert poi_counts["museum"] == 1
    assert poi_counts["restaurant"] == 1
    
    visitor_pois = system.list_visitor_pois(visitor1_id)
    assert len(visitor_pois) == 2
    
    visitor_counts = system.get_poi_count_per_visitor()
    assert visitor_counts[visitor1_id] == 2
    assert visitor_counts[visitor2_id] == 1
    
    print("POI System tests passed")


def test_config_loader():
    """Test configuration loader."""
    print("Testing Config Loader...")
    
    # Create a simple test config
    test_config = {
        'poi_types': {
            'museum': {
                'required_attributes': ['entry_fee']
            }
        },
        'pois': [
            {
                'name': 'Test Museum',
                'x': 100,
                'y': 200,
                'type': 'museum',
                'attributes': {
                    'entry_fee': 15
                }
            }
        ],
        'visitors': [
            {
                'name': 'Test Visitor',
                'nationality': 'USA',
                'visits': [
                    {
                        'poi_id': 'poi_1',
                        'date': '15/01/2024',
                        'rating': 8
                    }
                ]
            }
        ]
    }
    
    # Save test config
    import yaml
    with open('test_config.yaml', 'w') as f:
        yaml.dump(test_config, f)
    
    # Load test config
    system = POISystem()
    loader = ConfigLoader()
    
    success = loader.load_config('test_config.yaml', system)
    assert success
    
    # Verify loaded data
    assert len(system.poi_type_manager) == 1
    assert len(system.map) == 1
    assert len(system.visitors) == 1
    
    # Clean up
    import os
    os.remove('test_config.yaml')
    
    print("Config Loader tests passed")


def test_boundary_correctness():
    """Test boundary correctness with epsilon."""
    print("Testing boundary correctness...")
    
    map_obj = Map()
    
    # Add POIs at specific distances
    poi1_id = map_obj.add_poi("POI1", 100, 100, "test", {})
    poi2_id = map_obj.add_poi("POI2", 103, 104, "test", {})  # Distance = 5
    
    # Test exact distance (3-4-5 triangle)
    center_x, center_y = 100, 100
    target_distance = 5.0
    
    exact_pois = map_obj.find_pois_exactly_at_distance(center_x, center_y, target_distance)
    assert len(exact_pois) == 1
    
    # Test epsilon tolerance
    epsilon = Map.EPSILON
    nearby_pois = map_obj.find_pois_exactly_at_distance(center_x, center_y, target_distance + epsilon/2)
    assert len(nearby_pois) == 1  # Should still find it
    
    far_pois = map_obj.find_pois_exactly_at_distance(center_x, center_y, target_distance + epsilon * 2)
    assert len(far_pois) == 0  # Should not find it
    
    print("Boundary correctness tests passed")


def run_all_tests():
    print("Running POI Management System Tests...\n")
    
    try:
        test_poi()
        test_visitor()
        test_poi_type()
        test_map()
        test_poi_system()
        test_config_loader()
        test_boundary_correctness()
        
        print("\n All tests passed!")
        
    except Exception as e:
        print(f"\n Test failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
