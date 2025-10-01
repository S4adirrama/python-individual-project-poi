from collections import Counter
import math

from poi import POI


class Map:
    
    GRID_SIZE = 1000
    EPSILON = 1e-9  # For floating-point comparisons
    
    def __init__(self):
        #create empty map
        self._pois = {}
        self._next_id = 1
    
    def add_poi(self, name, x, y, poi_type, attributes=None):
        poi_id = f"poi_{self._next_id}"
        self._next_id += 1
        
        poi = POI(poi_id, name, x, y, poi_type, attributes)
        self._pois[poi_id] = poi
        return poi_id
    
    def remove_poi(self, poi_id):

        if poi_id in self._pois:
            del self._pois[poi_id]
            return True
        return False
    
    def get_poi(self, poi_id):
        return self._pois.get(poi_id)
    
    def get_all_pois(self):
        return list(self._pois.values())
    
    def get_pois_by_type(self, poi_type):
        return [poi for poi in self._pois.values() if poi.poi_type == poi_type]
    
    def get_poi_types_in_use(self):
        return {poi.poi_type for poi in self._pois.values()}
    
    def get_poi_count_by_type(self):
        return Counter(poi.poi_type for poi in self._pois.values())
    
    def find_minimum_distance_pair(self):
        if len(self._pois) < 2:
            raise ValueError("Need at least 2 POIs to find minimum distance pair")
        
        min_distance = float('inf')
        min_pair = (None, None)
        
        pois = list(self._pois.values())
        for i in range(len(pois)):
            for j in range(i + 1, len(pois)):
                distance = pois[i].distance_to(pois[j].x, pois[j].y)
                if distance < min_distance:
                    min_distance = distance
                    min_pair = (pois[i], pois[j])
        
        return min_pair[0], min_pair[1], min_distance
    
    def find_pois_within_radius(self, x, y, radius):
        result = []
        for poi in self._pois.values():
            distance = poi.distance_to(x, y)
            if distance <= radius:
                result.append((poi, distance))
        return result
    
    def find_pois_exactly_at_distance(self, x, y, distance):
        result = []
        for poi in self._pois.values():
            actual_distance = poi.distance_to(x, y)
            if abs(actual_distance - distance) < self.EPSILON:
                result.append((poi, actual_distance))
        return result
    
    def find_k_closest_pois(self, x, y, k):
        distances = []
        for poi in self._pois.values():
            distance = poi.distance_to(x, y)
            distances.append((poi, distance))
        
        # Sort by distance, then by POI ID for deterministic ordering
        distances.sort(key=lambda x: (x[1], x[0].poi_id))
        
        return distances[:k]
    
    def is_within_bounds(self, x, y):
        return 0 <= x <= self.GRID_SIZE and 0 <= y <= self.GRID_SIZE
    
    def get_poi_at_position(self, x, y):
        return [poi for poi in self._pois.values() if poi.x == x and poi.y == y]
    
    def get_grid_stats(self):
        return {
            "total_pois": len(self._pois),
            "next_id": self._next_id,
            "grid_size": self.GRID_SIZE
        }
    
    def __len__(self):
        return len(self._pois)
    
    def __contains__(self, poi_id):
        return poi_id in self._pois
