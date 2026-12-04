"""Tiny JSON-Schema subset validator (type, required, properties, enum, minimum, maximum, minItems, items). No dependencies."""
def validate(inst, schema, path="$"):
    errs = []
    t = schema.get("type")
    tmap = {"object": dict, "array": list, "string": str, "boolean": bool}
    if t == "number":
        if isinstance(inst, bool) or not isinstance(inst, (int, float)): return [f"{path}: expected number"]
    elif t == "integer":
        if isinstance(inst, bool) or not isinstance(inst, int): return [f"{path}: expected integer"]
    elif t in tmap and not isinstance(inst, tmap[t]): return [f"{path}: expected {t}"]
    if "enum" in schema and inst not in schema["enum"]: errs.append(f"{path}: {inst!r} not in {schema['enum']}")
    if isinstance(inst, (int, float)) and not isinstance(inst, bool):
        if "minimum" in schema and inst < schema["minimum"]: errs.append(f"{path}: {inst} < minimum {schema['minimum']}")
        if "maximum" in schema and inst > schema["maximum"]: errs.append(f"{path}: {inst} > maximum {schema['maximum']}")
    if isinstance(inst, dict):
        for r in schema.get("required", []):
            if r not in inst: errs.append(f"{path}: missing required '{r}'")
        for k, sub in schema.get("properties", {}).items():
            if k in inst: errs += validate(inst[k], sub, f"{path}.{k}")
    if isinstance(inst, list):
        if "minItems" in schema and len(inst) < schema["minItems"]: errs.append(f"{path}: fewer than {schema['minItems']} items")
        if "items" in schema:
            for i, x in enumerate(inst): errs += validate(x, schema["items"], f"{path}[{i}]")
    return errs
