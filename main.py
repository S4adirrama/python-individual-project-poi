import sys
import os
from poi_system import POISystem
from config_loader import ConfigLoader


def show_menu():
    menu = """
==================================================
POI MANAGEMENT SYSTEM
==================================================
1. Load Configuration
2. Show System Statistics
3. POI Queries
4. Visitor Queries
5. Add POI
6. Add Visitor
7. Record Visit
0. Exit
==================================================
"""
    print(menu)


def show_poi_menu():
    menu = """
POI QUERIES:
1. List POIs by type
2. Find minimum distance POI pair
3. Count POIs per type
4. Find POIs within radius
5. Find k closest POIs
6. Find POIs at exact distance (boundary)
0. Back to main menu
"""
    print(menu)


def show_visitor_menu():
    menu = """
VISITOR QUERIES:
1. List POIs visited by visitor
2. Count visitors per POI
3. Count POIs per visitor
4. Top k visitors by POI count
5. Top k POIs by visitor count
6. Coverage fairness (visitors with min POIs across min types)
0. Back to main menu
"""
    print(menu)


def handle_poi_queries(system):
    """Handle POI query menu."""
    while True:
        show_poi_menu()
        choice = int(input("Enter choice: "))
        
        if choice == 0:
            break
        elif choice == 1:
            # List POIs by type
            poi_types = system.poi_type_manager.get_type_names()
            if not poi_types:
                print("No POI types available.")
                continue
            
            print("\nAvailable POI types:")
            for i, poi_type in enumerate(poi_types, 1):
                print(f"{i}. {poi_type}")
            
            type_choice = int(input("Select type (number): "))
            selected_type = poi_types[type_choice - 1]
            
            pois = system.list_pois_by_type(selected_type)
            print(f"\nPOIs of type '{selected_type}' ({len(pois)}):")
            for poi in pois:
                print(f"  {poi}")
        
        elif choice == 2:
            try:
                poi1, poi2, distance = system.find_minimum_distance_poi_pair()
                print(f"\nMinimum distance POI pair:")
                print(f"  {poi1.name} ({poi1.poi_id}) at ({poi1.x},{poi1.y})")
                print(f"  {poi2.name} ({poi2.poi_id}) at ({poi2.x},{poi2.y})")
                print(f"  Distance: {distance:.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == 3:
            # POI count by type
            counts = system.get_poi_count_by_type()
            print(f"\nPOI counts by type:")
            for poi_type, count in counts.items():
                print(f"  {poi_type}: {count}")
        
        elif choice == 4:
            # POIs within radius
            x = int(input("Enter x coordinate: "))
            y = int(input("Enter y coordinate: "))
            radius = float(input("Enter radius: "))
            
            pois_with_distance = system.find_pois_within_radius(x, y, radius)
            print(f"\nPOIs within radius {radius} of ({x},{y}) ({len(pois_with_distance)}):")
            for poi, distance in pois_with_distance:
                print(f"  {poi.name} ({poi.poi_id}) at ({poi.x},{poi.y}) - distance: {distance:.2f}")
        
        elif choice == 5:
            # k closest POIs
            x = int(input("Enter x coordinate: "))
            y = int(input("Enter y coordinate: "))
            k = int(input("Enter k: "))
            
            closest_pois = system.find_k_closest_pois(x, y, k)
            print(f"\n{k} closest POIs to ({x},{y}):")
            for poi, distance in closest_pois:
                print(f"  {poi.name} ({poi.poi_id}) at ({poi.x},{poi.y}) - distance: {distance:.2f}")
        
        elif choice == 6:
            # POIs at exact distance
            x = int(input("Enter x coordinate: "))
            y = int(input("Enter y coordinate: "))
            distance = float(input("Enter exact distance: "))
            
            boundary_pois = system.find_pois_exactly_at_distance(x, y, distance)
            print(f"\nPOIs exactly at distance {distance} from ({x},{y}) ({len(boundary_pois)}):")
            for poi, actual_distance in boundary_pois:
                print(f"  {poi.name} ({poi.poi_id}) at ({poi.x},{poi.y}) - distance: {actual_distance:.2f}")
        
        input("\nPress Enter to continue...")


def handle_visitor_queries(system):
    while True:
        show_visitor_menu()
        choice = int(input("Enter choice: "))
        
        if choice == 0:
            break
        elif choice == 1:
            # List POIs visited by visitor
            visitors = list(system.visitors.values())
            if not visitors:
                print("No visitors available.")
                continue
            
            print("\nAvailable visitors:")
            for i, visitor in enumerate(visitors, 1):
                print(f"{i}. {visitor.name} ({visitor.visitor_id})")
            
            visitor_choice = int(input("Select visitor (number): "))
            selected_visitor = visitors[visitor_choice - 1]
            
            visits = system.list_visitor_pois(selected_visitor.visitor_id)
            print(f"\nPOIs visited by {selected_visitor.name} ({len(visits)}):")
            for poi_id, poi_name, date in visits:
                print(f"  {poi_name} ({poi_id}) on {date}")
        
        elif choice == 2:
            # Count visitors per POI
            counts = system.get_visitor_count_per_poi()
            print(f"\nVisitor counts per POI:")
            for poi_id, count in counts.items():
                poi = system.map.get_poi(poi_id)
                poi_name = poi.name if poi else poi_id
                print(f"  {poi_name} ({poi_id}): {count} visitors")
        
        elif choice == 3:
            # Count POIs per visitor
            counts = system.get_poi_count_per_visitor()
            print(f"\nPOI counts per visitor:")
            for visitor_id, count in counts.items():
                visitor = system.get_visitor(visitor_id)
                visitor_name = visitor.name if visitor else visitor_id
                print(f"  {visitor_name} ({visitor_id}): {count} POIs")
        
        elif choice == 4:
            # Top k visitors by POI count
            k = int(input("Enter k: "))
            top_visitors = system.get_top_k_visitors_by_poi_count(k)
            print(f"\nTop {k} visitors by POI count:")
            for visitor_id, visitor_name, count in top_visitors:
                print(f"  {visitor_name} ({visitor_id}): {count} POIs")
        
        elif choice == 5:
            # Top k POIs by visitor count
            k = int(input("Enter k: "))
            top_pois = system.get_top_k_pois_by_visitor_count(k)
            print(f"\nTop {k} POIs by visitor count:")
            for poi_id, poi_name, count in top_pois:
                print(f"  {poi_name} ({poi_id}): {count} visitors")
        
        elif choice == 6:
            # Coverage fairness
            min_pois = int(input("Enter minimum POIs: "))
            min_types = int(input("Enter minimum POI types: "))
            
            coverage_visitors = system.find_visitors_with_coverage_fairness(min_pois, min_types)
            print(f"\nVisitors with at least {min_pois} POIs across {min_types} types ({len(coverage_visitors)}):")
            for visitor_id, name, nationality, total_pois, distinct_types in coverage_visitors:
                print(f"  {name} ({nationality}) - {total_pois} POIs, {distinct_types} types")
        
        input("\nPress Enter to continue...")


def main():
    system = POISystem()
    config_loader = ConfigLoader()
    
    config_loader.load_config("sample_config.yaml", system)
    print("Loaded sample configuration automatically.")
    
    while True:
        show_menu()
        choice = int(input("Enter choice: "))
        
        if choice == 0:
            print("Goodbye!")
            break
        elif choice == 1:
            # Load configuration
            config_file = input("Enter config file path: ").strip()
            if config_file and os.path.exists(config_file):
                if config_loader.load_config(config_file, system):
                    print(f"Configuration loaded from {config_file}")
                else:
                    print(f"Failed to load configuration from {config_file}")
            else:
                print("File not found or empty filename.")
        
        elif choice == 2:
            stats = system.get_system_stats()
            print(f"\n=== System Statistics ===")
            print(f"Total POIs: {stats['total_pois']}")
            print(f"Total Visitors: {stats['total_visitors']}")
            print(f"Total POI Types: {stats['total_poi_types']}")
            print(f"Total Visits: {stats['total_visits']}")
            print(f"Visitors with Visits: {stats['visitors_with_visits']}")
            
            print(f"\nPOI Types:")
            for poi_type, count in stats['poi_types'].items():
                print(f"  {poi_type}: {count}")
        
        elif choice == 3:
            # POI queries
            handle_poi_queries(system)
        
        elif choice == 4:
            # Visitor queries
            handle_visitor_queries(system)
        
        elif choice == 5:
            # Add POI
            print("\nAdd New POI:")
            name = input("POI name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            
            x = int(input("X coordinate: "))
            y = int(input("Y coordinate: "))
            
            poi_types = system.poi_type_manager.get_type_names()
            if not poi_types:
                print("No POI types available. Please load a configuration first.")
                continue
            
            print("\nAvailable POI types:")
            for i, poi_type in enumerate(poi_types, 1):
                print(f"{i}. {poi_type}")
            
            type_choice = int(input("Select type (number): "))
            selected_type = poi_types[type_choice - 1]
            
            # Get required attributes
            poi_type_obj = system.poi_type_manager.get_type(selected_type)
            attributes = {}
            for attr in poi_type_obj.required_attributes:
                value = input(f"Enter {attr}: ").strip()
                if value:
                    attributes[attr] = value
            
            try:
                poi_id = system.add_poi(name, x, y, selected_type, attributes)
                print(f"Added POI: {poi_id}")
            except Exception as e:
                print(f"Error adding POI: {e}")
        
        elif choice == 6:
            # Add visitor
            print("\nAdd New Visitor:")
            name = input("Visitor name: ").strip()
            nationality = input("Nationality: ").strip()
            
            if name and nationality:
                try:
                    visitor_id = system.add_visitor(name, nationality)
                    print(f"Added visitor: {visitor_id}")
                except Exception as e:
                    print(f"Error adding visitor: {e}")
            else:
                print("Name and nationality cannot be empty.")
        
        elif choice == 7:
            # Record visit
            visitors = list(system.visitors.values())
            pois = system.map.get_all_pois()
            
            
            print("\nAvailable visitors:")
            for i, visitor in enumerate(visitors, 1):
                print(f"{i}. {visitor.name} ({visitor.visitor_id})")
            
            visitor_choice = int(input("Select visitor (number): "))
            selected_visitor = visitors[visitor_choice - 1]
            
            print("\nAvailable POIs:")
            for i, poi in enumerate(pois, 1):
                print(f"{i}. {poi.name} ({poi.poi_id})")
            
            poi_choice = int(input("Select POI (number): "))
            selected_poi = pois[poi_choice - 1]
            
            date = input("Visit date (dd/mm/yyyy): ").strip()
            rating_input = input("Rating (1-10, optional): ").strip()
            
            rating = None
            if rating_input:
                rating = int(rating_input)
            
            try:
                system.add_visit(selected_visitor.visitor_id, selected_poi.poi_id, date, rating)
                print("Visit recorded successfully.")
            except Exception as e:
                print(f"Error recording visit: {e}")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()