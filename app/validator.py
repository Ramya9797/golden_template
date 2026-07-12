import yaml


REQUIRED_FIELDS = [
    "name",
    "owner",
    "environment"
]


def validate_yaml(file_content: bytes):

    data = yaml.safe_load(file_content)


    missing = []


    for field in REQUIRED_FIELDS:

        if field not in data:

            missing.append(field)



    return {

        "valid": len(missing) == 0,

        "findings": missing

    }