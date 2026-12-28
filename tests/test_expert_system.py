import sys, shutil, tempfile, os, re
root = os.path.join(os.path.dirname(__file__), ".."); sys.path[:0] = [root, os.path.join(root, "backend")]
import database_operations as db
tmp = os.path.join(tempfile.mkdtemp(), "t.db"); shutil.copy(db.DB_PATH, tmp); db.DB_PATH = tmp  # never touch real data
from app import app, QUESTIONS
from inference_engine import generate_recommendation, get_rules_by_field
from chaining import forward_chain, backward_chain

rule = get_rules_by_field("Computer Science")[0]
full = {"Field": "Computer Science", **{q["attribute"]: ("Yes" if q["options"][0][0] == "Yes" else q["options"][-1][0]) for q in QUESTIONS}}
low = {"Field": "Computer Science", **{q["attribute"]: q["options"][0][0] for q in QUESTIONS}}
part = {**full, "Problem_Solving_Skills": "Beginner"}
def show(name, ok, actual): print(("PASS" if ok else "FAIL"), "|", name, "|", actual)
def top(p): return [(c["career"], c["match_percentage"]) for c in generate_recommendation(p)["careers"]]
r = generate_recommendation(full); show("full match + multiple", len(r["careers"]) == 3 and r["careers"][0]["match_percentage"] == 100, top(full))
c = [x for x in generate_recommendation(part)["careers"] if x["unmatched_conditions"]]
show("partial match", any(x[1] < 100 for x in top(part)), top(part))
show("no match", top(low) == [], top(low))
t = forward_chain(full)[1]; show("forward chaining", t[0].startswith("Rule 106") and len(t) > 1, t[:2])
a = backward_chain(rule["career"], "Computer Science", {}); show("backward asks missing fact", a["status"] == "ask", (a["attribute"], a["rule_id"]))
for p, want in ((full, "proven"), (part, "not proven")):
    b = backward_chain(rule["career"], "Computer Science", p); show("backward " + want, b["status"] == want, [x["name"] for x in b["checks"] if not x["ok"]])
bad = generate_recommendation({"Field": "Law"}); show("incomplete input", bad["status"] == "error", bad["message"])

w = app.test_client()
w.post("/field", data={"field": "Computer Science"})
x = w.post("/profile", data={"full_name": ""}); show("blank name rejected", x.status_code == 400, x.status_code)
w.post("/profile", data={"full_name": "Test", "study_level": "Degree", "current_year": 2, "expected_graduation_year": 2028})
w.get("/assessment/start")
show("why question", "Why am I being asked" in w.get("/assessment/question/1").text, "shown")
for i, q in enumerate(QUESTIONS, 1):
    w.post(f"/assessment/question/{i}", data={"answer": part[q["attribute"]], "action": "next"})
w.post("/results"); h = w.get("/results").text
for label in ("Why This Career?", "Requirements Not Yet Met", "Forward chaining trace"):
    show("results page: " + label, label in h, label in h)
g = {"career": rule["career"]}; h = w.get("/goal", query_string=g).text
show("goal page asks why", "Why am I asking?" in h, "shown")
for _ in range(20):
    if "Why am I asking?" not in h: break
    vals = re.findall(r'name="answer" value="([^"]+)"', h)
    w.post("/goal", query_string=g, data={"answer": "Yes" if "Yes" in vals else vals[-1]}); h = w.get("/goal", query_string=g).text
show("goal page concludes", "Goal proven" in h, "Goal proven" in h)
