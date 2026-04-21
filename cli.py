import argparse
import sys
import os
from generator import DatasetGenerator
from utils import log_error, print_summary

def main():
    parser = argparse.ArgumentParser(description="🧪 Prompt Dataset Generator")
    parser.add_argument("--config", required=True, help="Path to JSON configuration file")
    parser.add_argument("--output", required=True, help="Path to save the generated JSONL dataset")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of prompts to generate")
    
    args = parser.parse_args()

    # Ensure output directory exists
    output_dir = os.path.dirname(args.output)
    if output_dir and not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
        except Exception as e:
            log_error(f"Could not create output directory: {e}")
            sys.exit(1)

    try:
        gen = DatasetGenerator(args.config)
        total_rendered = gen.generate(args.output, args.limit)
        print_summary(total_rendered, args.output)
    except Exception as e:
        log_error(f"Execution failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
