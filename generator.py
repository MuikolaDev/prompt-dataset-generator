import json
import itertools
from jinja2 import Template
from utils import log_info, log_error

class DatasetGenerator:
    def __init__(self, config_path: str):
        self.config_path = config_path
        self.template_str = ""
        self.variables = {}
        self.load_config()

    def load_config(self):
        try:
            with open(self.config_path, 'r') as f:
                data = json.load(f)
            self.template_str = data.get('template', '')
            self.variables = data.get('variables', {})
            log_info(f"Loaded configuration from {self.config_path}")
        except Exception as e:
            log_error(f"Failed to load configuration: {e}")
            raise

    def get_combinations(self):
        # Extract keys and their corresponding lists of values
        keys = list(self.variables.keys())
        values = list(self.variables.values())
        
        # Calculate Cartesian product of all value lists
        product = list(itertools.product(*values))
        
        # Map back to list of dictionaries
        combinations = [dict(zip(keys, p)) for p in product]
        log_info(f"Calculated {len(combinations)} possible combinatorial permutations.")
        return combinations

    def generate(self, output_path: str, limit: int = None):
        template = Template(self.template_str)
        combinations = self.get_combinations()
        
        if limit and limit < len(combinations):
            combinations = combinations[:limit]
            log_info(f"Limiting generation to {limit} prompts.")

        rendered_count = 0
        try:
            with open(output_path, 'w') as f:
                for combo in combinations:
                    prompt_text = template.render(**combo)
                    
                    # Create JSONL entry
                    jsonl_entry = {
                        "prompt": prompt_text,
                        "metadata": combo
                    }
                    f.write(json.dumps(jsonl_entry) + '\n')
                    rendered_count += 1
            
            return rendered_count
        except Exception as e:
            log_error(f"Failed to generate dataset: {e}")
            raise
