from poi import POI
from visitor import Visitor, Visit
from poi_type import POITypeManager
from map import Map


class POISystem:
    
    def __init__(self):
        self.map = Map()
        self.visitors = {}
        self.poi_type_manager = POITypeManager()
        self._next_visitor_id = 1
    
    # POI Management Methods
    def add_poi_type(self, type_name, required_attributes=None):
        self.poi_type_manager.add_type(type_name, required_attributes)
    
    def remove_poi_type(self, type_name):
        used_types = self.map.get_poi_types_in_use()
        self.poi_type_manager.remove_type(type_name, used_types)
    
    def add_poi(self, name, x, y, poi_type, attributes=None):
        # Validate POI type exists
        if poi_type not in self.poi_type_manager:
            raise ValueError(f"Unknown POI type: {poi_type}")
        
        # Validate attributes
        missing_attrs = self.poi_type_manager.validate_poi_attributes(poi_type, attributes or {})
        if missing_attrs:
            raise ValueError(f"Missing required attributes for {poi_type}: {missing_attrs}")
        
        return self.map.add_poi(name, x, y, poi_type, attributes)
    
    def remove_poi(self, poi_id):
        return self.map.remove_poi(poi_id)
    
    def get_poi(self, poi_id):
        return self.map.get_poi(poi_id)
    
    # Visitor Management Methods
    def add_visitor(self, name, nationality):
        visitor_id = f"visitor_{self._next_visitor_id}"
        self._next_visitor_id += 1
        
        visitor = Visitor(visitor_id, name, nationality)
        self.visitors[visitor_id] = visitor
        return visitor_id
    
    def get_visitor(self, visitor_id):
        return self.visitors.get(visitor_id)
    
    def add_visit(self, visitor_id, poi_id, date, rating=None):
        if visitor_id not in self.visitors:
            raise ValueError(f"Visitor {visitor_id} not found")
        
        if poi_id not in self.map:
            raise ValueError(f"POI {poi_id} not found")
        
        self.visitors[visitor_id].add_visit(poi_id, date, rating)
    
    # POI Query Methods
    def list_pois_by_type(self, poi_type):
        return self.map.get_pois_by_type(poi_type)
    
    def find_minimum_distance_poi_pair(self):
        return self.map.find_minimum_distance_pair()
    
    def get_poi_count_by_type(self):
        return self.map.get_poi_count_by_type()
    
    def find_pois_within_radius(self, x, y, radius):
        return self.map.find_pois_within_radius(x, y, radius)
    
    def find_k_closest_pois(self, x, y, k):
        return self.map.find_k_closest_pois(x, y, k)
    
    def find_pois_exactly_at_distance(self, x, y, distance):
        return self.map.find_pois_exactly_at_distance(x, y, distance)
    
    def list_visitor_pois(self, visitor_id):
        visitor = self.get_visitor(visitor_id)
        if not visitor:
            return []
        
        result = []
        for visit in visitor.get_visits():
            poi = self.map.get_poi(visit.poi_id)
            if poi:
                result.append((visit.poi_id, poi.name, visit.date))
        return result
    
    def get_visitor_count_per_poi(self):
        poi_visitor_counts = {}
        
        for poi_id in self.map._pois.keys():
            unique_visitors = set()
            for visitor in self.visitors.values():
                if poi_id in visitor.get_unique_pois_visited():
                    unique_visitors.add(visitor.visitor_id)
            poi_visitor_counts[poi_id] = len(unique_visitors)
        
        return poi_visitor_counts
    
    def get_poi_count_per_visitor(self):
        visitor_poi_counts = {}
        
        for visitor in self.visitors.values():
            visitor_poi_counts[visitor.visitor_id] = visitor.get_unique_poi_count()
        
        return visitor_poi_counts
    
    def get_top_k_visitors_by_poi_count(self, k):
        visitor_counts = []
        for visitor in self.visitors.values():
            poi_count = visitor.get_unique_poi_count()
            visitor_counts.append((visitor.visitor_id, visitor.name, poi_count))
        
        visitor_counts.sort(key=lambda x: (-x[2], x[0]))
        
        return visitor_counts[:k]
    
    def get_top_k_pois_by_visitor_count(self, k):
        poi_counts = self.get_visitor_count_per_poi()
        poi_list = []
        
        for poi_id, count in poi_counts.items():
            poi = self.map.get_poi(poi_id)
            if poi:
                poi_list.append((poi_id, poi.name, count))
        
        poi_list.sort(key=lambda x: (-x[2], x[0]))
        
        return poi_list[:k]
    
    def find_visitors_with_coverage_fairness(self, min_pois, min_types):
        result = []
        
        poi_type_map = {poi.poi_id: poi.poi_type for poi in self.map.get_all_pois()}
        
        for visitor in self.visitors.values():
            total_pois = visitor.get_unique_poi_count()
            distinct_types = len(visitor.get_unique_poi_types_visited(poi_type_map))
            
            if total_pois >= min_pois and distinct_types >= min_types:
                result.append((visitor.visitor_id, visitor.name, visitor.nationality, total_pois, distinct_types))
        
        result.sort(key=lambda x: (-x[3], x[0]))
        
        return result
    
    def get_system_stats(self):
        """Get overall system statistics."""
        poi_type_counts = self.map.get_poi_count_by_type()
        visitor_counts = self.get_poi_count_per_visitor()
        
        return {
            "total_pois": len(self.map),
            "total_visitors": len(self.visitors),
            "total_poi_types": len(self.poi_type_manager),
            "poi_types": dict(poi_type_counts),
            "visitors_with_visits": len([v for v in self.visitors.values() if v.get_visit_count() > 0]),
            "total_visits": sum(v.get_visit_count() for v in self.visitors.values())
        }
