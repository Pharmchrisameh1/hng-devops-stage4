import yaml

with open("manifest.yaml") as f:
    manifest = yaml.safe_load(f)

assert "services" in manifest
assert "nginx" in manifest
assert "network" in manifest

print("Manifest validation passed")
