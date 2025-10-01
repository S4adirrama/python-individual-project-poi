import math


class POI:
    def __init__(self, poi_id, name, x, y, poi_type, attributes=None):
        """Initialize POI with validation."""
        if not (0 <= x <= 1000 and 0 <= y <= 1000):
            raise ValueError(f"Coordinates must be between 0-1000, got ({x}, {y})")
        
        self._data = (poi_id, name, x, y, poi_type, tuple(attributes.items()) if attributes else ())
    
    @property
    def poi_id(self):
        return self._data[0]
    
    @property
    def name(self):
        return self._data[1]
    
    @property
    def x(self):
        return self._data[2]
    
    @property
    def y(self):
        return self._data[3]
    
    @property
    def poi_type(self):
        return self._data[4]
    
    @property
    def attributes(self):
        return dict(self._data[5])
    
    def distance_to(self, x, y):
        return math.sqrt((self.x - x) ** 2 + (self.y - y) ** 2)
    
    def __eq__(self, other):
        if not isinstance(other, POI):
            return False
        return self.poi_id == other.poi_id
    
    def __hash__(self):
        return hash(self.poi_id)
    
    def __repr__(self):
        return f"POI(id={self.poi_id}, name={self.name}, pos=({self.x},{self.y}), type={self.poi_type})"
    
    def __str__(self):
        attrs_str = ", ".join([f"{k}={v}" for k, v in self.attributes.items()])
        return f"{self.name} ({self.poi_id}) at ({self.x},{self.y}) - {self.poi_type}" + (f" [{attrs_str}]" if attrs_str else "")
