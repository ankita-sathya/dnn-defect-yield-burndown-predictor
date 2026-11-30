import json

def defect_yield_curve(defects: list) -> list:
    """Calculate the defect yield curve."""
    return [sum(defects[:i+1]) for i in range(len(defects))]

def t_remaining_days(defect_yield: float, target_yield: float) -> float:
    """Calculate the remaining stabilization days."""
    return (target_yield - defect_yield) / defect_yield if defect_yield else 0

def demo() -> dict:
    """Run the demo functions on small built-in realistic sample data."""
    defects = [10, 20, 30, 40, 50]
    target_yield = 200
    return {
        "defect_yield_curve": defect_yield_curve(defects),
        "remaining_days": t_remaining_days(sum(defects), target_yield)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
