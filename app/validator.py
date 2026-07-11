import yaml

REQUIRED_FIELDS = ["name", "owner", "environment"]

def validate_yaml(file_content: bytes):
    data = yaml.safe_load(file_content)

    missing = [field for field in REQUIRED_FIELDS if field not in data]

    return {
        "valid": len(missing) == 0,
        "missing": missing
    }