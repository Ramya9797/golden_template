from app.validator import validate_yaml

def test_valid():

    yaml_data=b"""

name: server

owner: ramya

environment: dev

"""

    result=validate_yaml(yaml_data)

    assert result["valid"]==True