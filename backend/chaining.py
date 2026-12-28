"""Forward and backward chaining over the existing knowledge base."""
from inference_engine import get_rules_by_field

# System rules 104-108: IF Field is X THEN the X rule set is active
ACTIVATION = {"Engineering": 104, "Law": 105, "Computer Science": 106,
              "Business": 107, "Architecture": 108}


def forward_chain(facts):
    """Data-driven: fire rules on working memory until no new fact appears."""
    memory, trace = dict(facts), []
    rules = [(rid, {"Field": [f]}, ("RuleSet", f)) for f, rid in ACTIVATION.items()]
    for field in ACTIVATION:
        for r in get_rules_by_field(field):
            rules.append((r["rule_id"], {"RuleSet": [field], **r["conditions"]},
                          ("Career: " + r["career"], True)))
    fired, changed = set(), True
    while changed:
        changed = False
        for rid, conditions, (name, value) in rules:
            if rid not in fired and all(memory.get(k) in v for k, v in conditions.items()):
                memory[name] = value
                fired.add(rid)
                trace.append(f"Rule {rid} fired: {name} = {value}")
                changed = True
    return memory, trace


def backward_chain(goal, field, facts):
    """Goal-driven: check only rules that conclude the goal; stop to ask for a missing fact."""
    memory = {**facts, "Field": field}
    result = None
    for rule in get_rules_by_field(field):
        if rule["career"] != goal:
            continue
        checks = []
        for name, allowed in rule["conditions"].items():
            if name not in memory:
                return {"status": "ask", "attribute": name, "rule_id": rule["rule_id"],
                        "allowed": allowed}
            checks.append({"name": name.replace("_", " "), "value": memory[name],
                           "required": " or ".join(allowed), "ok": memory[name] in allowed})
        result = {"status": "proven" if all(c["ok"] for c in checks) else "not proven",
                  "rule_id": rule["rule_id"], "activation": ACTIVATION[field],
                  "checks": checks}
        if result["status"] == "proven":
            break
    return result
