
class POIType:
    
    def __init__(self, type_name, required_attributes=None):
        #initialize POI type
        self.type_name = type_name
        self.required_attributes = set(required_attributes or [])
    
    def add_attribute(self, attribute_name):
        #add a required attribute to this POI type
        self.required_attributes.add(attribute_name)
    
    def remove_attribute(self, attribute_name):
        self.required_attributes.discard(attribute_name)
    
    def rename_attribute(self, old_name, new_name):
        if old_name in self.required_attributes:
            self.required_attributes.remove(old_name)
            self.required_attributes.add(new_name)
    
    def validate_attributes(self, attributes):
        missing = []
        for attr in self.required_attributes:
            if attr not in attributes:
                missing.append(attr)
        return missing
    
    def __eq__(self, other):
        if not isinstance(other, POIType):
            return False
        return self.type_name == other.type_name
    
    def __hash__(self):
        return hash(self.type_name)
    
    def __repr__(self):
        attrs_str = ", ".join(sorted(self.required_attributes))
        return f"POIType(name={self.type_name}, required_attributes=[{attrs_str}])"


class POITypeManager:
    
    def __init__(self):
        self._types = {}
    
    def add_type(self, type_name, required_attributes=None):
        if type_name in self._types:
            raise ValueError(f"POI type '{type_name}' already exists")
        
        self._types[type_name] = POIType(type_name, required_attributes)
    
    def remove_type(self, type_name, used_pois=None):
        if type_name not in self._types:
            raise ValueError(f"POI type '{type_name}' does not exist")
        
        if used_pois and type_name in used_pois:
            raise ValueError(f"Cannot delete POI type '{type_name}' - POIs of this type exist")
        
        del self._types[type_name]
    
    def rename_type(self, old_name, new_name, used_pois=None):
        if old_name not in self._types:
            raise ValueError(f"POI type '{old_name}' does not exist")
        
        if new_name in self._types:
            raise ValueError(f"POI type '{new_name}' already exists")
        
        if used_pois and old_name in used_pois:
            raise ValueError(f"Cannot rename POI type '{old_name}' - POIs of this type exist")
        
        old_type = self._types[old_name]
        new_type = POIType(new_name, list(old_type.required_attributes))
        
        del self._types[old_name]
        self._types[new_name] = new_type
    
    def get_type(self, type_name):
        return self._types.get(type_name)
    
    def get_all_types(self):
        return self._types.copy()
    
    def get_type_names(self):
        return list(self._types.keys())
    
    def validate_poi_attributes(self, poi_type, attributes):
        if poi_type not in self._types:
            return [f"Unknown POI type: {poi_type}"]
        
        return self._types[poi_type].validate_attributes(attributes)
    
    def __len__(self):
        return len(self._types)
    
    def __contains__(self, type_name: str):
        return type_name in self._types
