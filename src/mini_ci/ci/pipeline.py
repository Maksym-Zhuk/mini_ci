from ..files.exceptions import FileCorrupted
from ..files.yaml_file import YamlFile


def load_pipeline(path):
    """Read and validate a pipeline file. Raises FileNotFound / FileCorrupted."""
    pipeline = YamlFile(path).read()
    steps = pipeline.get("steps") if isinstance(pipeline, dict) else None
    if not steps or not all(isinstance(s, dict) and "name" in s and "run" in s for s in steps):
        raise FileCorrupted(f"{path}: expected a non-empty 'steps' list, each with 'name' and 'run'")
    return pipeline
