import yaml
import os
from poi_system import POISystem


class ConfigLoader:
    def __init__(self):
        pass
    
    def load_config(self, config_file, poi_system):
        if not os.path.exists(config_file):
            print(f"Configuration file not found: {config_file}")
            return False
        
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config_data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            print(f"Error parsing YAML file: {e}")
            return False
        except Exception as e:
            print(f"Error reading configuration file: {e}")
            return False
        
        try:
            self._load_poi_types(config_data.get('poi_types', {}), poi_system)
            
            self._load_pois(config_data.get('pois', []), poi_system)
            
            self._load_visitors(config_data.get('visitors', []), poi_system)
            
            print(f"Configuration loaded successfully from {config_file}")
            return True
            
        except Exception as e:
            print(f"Error loading configuration: {e}")
            return False
    
    def _load_poi_types(self, poi_types_data, poi_system):
        for type_name, type_config in poi_types_data.items():
            required_attributes = type_config.get('required_attributes', [])
            poi_system.add_poi_type(type_name, required_attributes)
    
    def _load_pois(self, pois_data, poi_system):
        for poi_data in pois_data:
            try:
                poi_system.add_poi(
                    name=poi_data['name'],
                    x=poi_data['x'],
                    y=poi_data['y'],
                    poi_type=poi_data['type'],
                    attributes=poi_data.get('attributes', {})
                )
            except Exception as e:
                print(f"Error loading POI {poi_data.get('name', 'unknown')}: {e}")
    
    def _load_visitors(self, visitors_data, poi_system):
        for visitor_data in visitors_data:
            try:
                visitor_id = poi_system.add_visitor(
                    name=visitor_data['name'],
                    nationality=visitor_data['nationality']
                )
                
                # Load visits
                for visit_data in visitor_data.get('visits', []):
                    poi_system.add_visit(
                        visitor_id=visitor_id,
                        poi_id=visit_data['poi_id'],
                        date=visit_data['date'],
                        rating=visit_data.get('rating')
                    )
                    
            except Exception as e:
                print(f"Error loading visitor {visitor_data.get('name', 'unknown')}: {e}")
    
