"""
Visitor class for tracking visits to POIs.
"""
from datetime import datetime
from collections import Counter


class Visit:
    """Represents a visit to a POI."""
    
    def __init__(self, poi_id, date, rating=None):
        """
        Initialize a visit.
        
        Args:
            poi_id: ID of the visited POI
            date: Date in dd/mm/yyyy format
            rating: Optional rating (1-10)
        """
        self.poi_id = poi_id
        self.date = date
        self.rating = rating
    
    def __repr__(self):
        rating_str = f", rating={self.rating}" if self.rating else ""
        return f"Visit(poi_id={self.poi_id}, date={self.date}{rating_str})"


class Visitor:
    """
    Visitor class with visit tracking capabilities.
    """
    
    def __init__(self, visitor_id, name, nationality):
        """Initialize visitor."""
        self.visitor_id = visitor_id
        self.name = name
        self.nationality = nationality
        self._visits = []
    
    def add_visit(self, poi_id, date, rating=None):
        """Add a visit to a POI."""
        visit = Visit(poi_id, date, rating)
        self._visits.append(visit)
    
    def get_visits(self):
        """Get all visits."""
        return self._visits.copy()
    
    def get_unique_pois_visited(self):
        """Get set of unique POI IDs visited."""
        return {visit.poi_id for visit in self._visits}
    
    def get_visit_count(self):
        """Get total number of visits."""
        return len(self._visits)
    
    def get_unique_poi_count(self):
        """Get number of unique POIs visited."""
        return len(self.get_unique_pois_visited())
    
    def get_poi_type_counts(self, poi_type_map):
        """
        Get count of visits per POI type.
        
        Args:
            poi_type_map: Dictionary mapping POI ID to POI type
        """
        poi_types = []
        for visit in self._visits:
            poi_type = poi_type_map.get(visit.poi_id, "unknown")
            poi_types.append(poi_type)
        return Counter(poi_types)
    
    def get_unique_poi_types_visited(self, poi_type_map):
        """Get set of unique POI types visited."""
        return {poi_type_map.get(poi_id, "unknown") for poi_id in self.get_unique_pois_visited()}
    
    def __eq__(self, other):
        """Check equality based on visitor ID."""
        if not isinstance(other, Visitor):
            return False
        return self.visitor_id == other.visitor_id
    
    def __hash__(self):
        """Hash based on visitor ID."""
        return hash(self.visitor_id)
    
    def __repr__(self):
        """String representation."""
        return f"Visitor(id={self.visitor_id}, name={self.name}, nationality={self.nationality}, visits={len(self._visits)})"
    
    def __str__(self):
        """Human-readable string."""
        return f"{self.name} ({self.nationality}) - {len(self._visits)} visits"
