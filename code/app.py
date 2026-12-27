from flask import Flask, render_template, request, url_for, session, redirect
from database import initialize_database, get_or_create_participant, save_score, get_current_scores, save_nasa_tlx, save_objective_1, save_objective_2, save_objective_3, record_page_entry, save_background, save_dispositional_trust, save_interface_event

app = Flask(__name__)
app.secret_key = "12345"
VERSION = 3

# 1 = Natural-language explanation
# 2 = Decomposed explanation
# 3 = Decomposed explanation + highlights

initialize_database()
@app.get("/")
def login_page():
    return render_template("login.html")

@app.post("/login")
def login():

    prolific_id = request.form["prolific_id"].strip()

    participant_id = get_or_create_participant(prolific_id, VERSION)

    session["participant_id"] = participant_id

    return redirect(url_for("welcome"))

@app.get("/welcome")
def welcome():

    if "participant_id" not in session:
        return redirect(url_for("login_page"))

    record_page_entry(session["participant_id"], "welcome")
    return render_template("welcome.html", participant_id=session["participant_id"])

@app.get("/background")
def background():

    if "participant_id" not in session:
        return redirect(url_for("login_page"))

    record_page_entry(session["participant_id"], "background")
    return render_template("background.html", participant_id=session["participant_id"])

@app.post("/background")
def save_background_questionnaire():
    save_background(
        participant_id=session["participant_id"],
        teaching=request.form.get("teaching"),
        grading=request.form.get("grading"),
        teaching_experience=request.form.get("teaching_experience"),
        grading_experience=request.form.get("grading_experience"),
        attention_check=request.form.get("attention_check")
    )

    return redirect(url_for("initial_questionnaire"))

@app.get("/initial_questionnaire")
def initial_questionnaire():

    if "participant_id" not in session:
        return redirect(url_for("login_page"))

    record_page_entry(session["participant_id"], "initial_questionnaire")
    return render_template("initial_questionnaire.html", participant_id=session["participant_id"])

@app.post("/initial_questionnaire")
def save_initial_questionnaire():
    save_dispositional_trust(
        participant_id=session["participant_id"],
        trust_1=request.form.get("trust_1"),
        trust_2=request.form.get("trust_2"),
        trust_3=request.form.get("trust_3"),
        trust_4=request.form.get("trust_4"),
        trust_5=request.form.get("trust_5"),
        trust_6=request.form.get("trust_6"),
        trust_7=request.form.get("trust_7")
    )

    return redirect(url_for("tutorial"))

@app.get("/tutorial")
def tutorial():

    if "participant_id" not in session:
        return redirect(url_for("login_page"))

    record_page_entry(session["participant_id"], "tutorial")
    return render_template("tutorial.html", participant_id=session["participant_id"], ver=VERSION)

@app.get("/assessment")
def assessment():

    if "participant_id" not in session:

        return redirect(url_for("login_page"))

    record_page_entry(session["participant_id"], "argument_1")
    participant_id = session.get("participant_id")
    scores = get_current_scores(
        participant_id,
        1
    )

    if VERSION == 1:
        return render_template("arg_1.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)
    elif VERSION == 2 or VERSION == 3:
        return render_template("argument_1.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)

@app.post("/save_score")
def save_score_route():

    participant_id = session["participant_id"]

    argument = int(request.form["argument"])
    criterion = request.form["criterion"]
    score = float(request.form["score"])

    save_score(
        participant_id,
        argument,
        criterion,
        score
    )

    return "", 204

@app.route("/argument_1")
def argument_1():
    participant_id = session.get("participant_id")
    record_page_entry(session["participant_id"], "argument_1")
    scores = get_current_scores(
        participant_id,
        1
    )

    record_page_entry(session["participant_id"], "argument_1")
    if VERSION == 1:
        return render_template("arg_1.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)
    elif VERSION == 2 or VERSION == 3:
        return render_template("argument_1.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)

@app.route("/argument_2")
def argument_2():
    participant_id = session.get("participant_id")
    scores = get_current_scores(
        participant_id,
        2
    )

    record_page_entry(session["participant_id"], "argument_2")
    if VERSION == 1:
        return render_template("arg_2.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)
    elif VERSION == 2 or VERSION == 3:
        return render_template("argument_2.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)

@app.route("/argument_3")
def argument_3():
    participant_id = session.get("participant_id")
    scores = get_current_scores(
        participant_id,
        3
    )

    record_page_entry(session["participant_id"], "argument_3")
    if VERSION == 1:
        return render_template("arg_3.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)
    elif VERSION == 2 or VERSION == 3:
        return render_template("argument_3.html", scores=scores, participant_id=session["participant_id"], ver=VERSION)

@app.route("/nasa_tlx")
def nasa_tlx():
    record_page_entry(session["participant_id"], "nasa_tlx")
    return render_template("nasa_tlx.html", participant_id=session["participant_id"])

@app.route("/app_save_nasa_tlx", methods=["POST"])
def app_save_nasa_tlx():

    participant_id = session["participant_id"]

    mental = int(request.form["mental"])
    physical = int(request.form["physical"])
    temporal = int(request.form["temporal"])
    attention_check = int(request.form["attention_check"])
    performance = int(request.form["performance"])
    effort = int(request.form["effort"])
    frustration = int(request.form["frustration"])

    save_nasa_tlx(
        participant_id,
        mental,
        physical,
        temporal,
        attention_check,
        performance,
        effort,
        frustration
    )

    return redirect(url_for("objective_1"))

@app.route("/objective_1", methods=["GET", "POST"])
def objective_1():

    if request.method == "POST":

        participant_id = session.get("participant_id")
        response = request.form["understanding_response"].strip()

        save_objective_1(
            participant_id,
            response
        )

        return redirect(url_for("objective_2"))

    participant_id = session.get("participant_id")

    scores = get_current_scores(
        participant_id,
        3
    )

    record_page_entry(session["participant_id"], "objective_1")
    if VERSION == 1:
        return render_template(
            "obj_1.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )
    elif VERSION == 2 or VERSION == 3:
        return render_template(
            "objective_1.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )

@app.route("/objective_2", methods=["GET", "POST"])
def objective_2():

    if request.method == "POST":

        participant_id = session.get("participant_id")
        response = request.form["understanding_response"].strip()

        save_objective_2(
            participant_id,
            response
        )

        return redirect(url_for("objective_3"))

    participant_id = session.get("participant_id")

    scores = get_current_scores(
        participant_id,
        2
    )
    record_page_entry(session["participant_id"], "objective_2")
    if VERSION == 1:
        return render_template(
            "obj_2.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )
    elif VERSION == 2 or VERSION == 3:
        return render_template(
            "objective_2.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )

@app.route("/objective_3", methods=["GET", "POST"])
def objective_3():

    if request.method == "POST":

        participant_id = session.get("participant_id")
        response = request.form["understanding_response"].strip()

        save_objective_3(
            participant_id,
            response
        )

        return redirect(url_for("thank_you"))

    participant_id = session.get("participant_id")

    scores = get_current_scores(
        participant_id,
        2
    )

    record_page_entry(session["participant_id"], "objective_3")
    if VERSION == 1:
        return render_template(
            "obj_3.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )
    elif VERSION == 2 or VERSION == 3:
        return render_template(
            "objective_3.html",
            scores=scores,
            participant_id=session["participant_id"],
            ver=VERSION
        )

@app.route("/thank_you")
def thank_you():
    record_page_entry(session["participant_id"], "thank_you")
    return render_template("thank_you.html", participant_id=session["participant_id"])

@app.route("/record_interface_event", methods=["POST"])
def record_interface_event():

    data = request.get_json()

    save_interface_event(
        participant_id=session["participant_id"],
        argument_id=data.get("argument_id"),
        event_type=data["event_type"],
        element_id=data.get("element_id")
    )

    return {"success": True}

if __name__ == '__main__':
    app.run(debug=True)