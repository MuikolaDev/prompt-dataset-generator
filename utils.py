class Color:
    # Strict Aesthetic Constraint: Only Emerald (Green), Amber (Yellow), Red, and Reset
    EMERALD = '\033[92m'
    AMBER = '\033[93m'
    RED = '\033[91m'
    RESET = '\033[0m'

def log_info(msg: str):
    print(f"{Color.EMERALD}[INFO]{Color.RESET} {msg}")

def log_warn(msg: str):
    print(f"{Color.AMBER}[WARN]{Color.RESET} {msg}")

def log_error(msg: str):
    print(f"{Color.RED}[ERROR]{Color.RESET} {msg}")

def print_summary(total_rendered: int, output_path: str):
    print("\n" + "="*45)
    print(f"{Color.EMERALD}🧪 PROMPT DATASET GENERATION COMPLETE{Color.RESET}")
    print("="*45)
    print(f"Total Prompts Generated: {Color.AMBER}{total_rendered}{Color.RESET}")
    print(f"Saved to: {output_path}")
    print("="*45 + "\n")
