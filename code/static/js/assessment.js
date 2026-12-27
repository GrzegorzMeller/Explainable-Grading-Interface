document.querySelectorAll(".criterion-header").forEach(header => {

    header.addEventListener("click", () => {

        const clickedCriterion = header.closest(".criterion");
        const opening = !clickedCriterion.classList.contains("open");

        // Close all other rubrics
        document.querySelectorAll(".criterion").forEach(criterion => {

            if (
                criterion !== clickedCriterion &&
                criterion.classList.contains("open")
            ) {

                criterion.classList.remove("open");

                recordInterfaceEvent(
                    "rubric_close",
                    criterion.dataset.view
                );
            }

        });

        if (opening) {

            clickedCriterion.classList.add("open");

            // Record opening of AI explanation
            recordInterfaceEvent(
                "rubric_open",
                clickedCriterion.dataset.view
            );
            if (pageConfig.ver === 3) {
            loadView(clickedCriterion.dataset.view);

            // Change statement only if this rubric specifies another statement

                if (clickedCriterion.dataset.statement) {
                    loadStatement(clickedCriterion.dataset.statement);
                } else {
                    loadStatement("statement_overview.html");
                }
            }
        } else {

            clickedCriterion.classList.remove("open");

            // Record closing of AI explanation
            recordInterfaceEvent(
                "rubric_close",
                clickedCriterion.dataset.view
            );

            loadView("overview.html");
            loadStatement("statement_overview.html");
        }

    });

});



async function loadView(view) {

    const response = await fetch(
        `/static/arguments/${pageConfig.currentArgument}/${view}`
    );

    const html = await response.text();

    document.getElementById("student-response").innerHTML = html;

}

async function loadStatement(file){

    const response = await fetch(
        `/static/arguments/${pageConfig.currentArgument}/${file}`
    );

    const html = await response.text();

    document.getElementById("statement-content").innerHTML = html;

}

loadStatement("statement_overview.html");
loadView("overview.html");

async function saveScore(form) {

    const formData = new FormData(form);

    const response = await fetch(form.action, {
        method: form.method,
        body: formData
    });

    if (!response.ok) {
        alert("Failed to save score.");
    }
}



//TOP-BAR SCRIPTS
function allScoresSelected() {

    const selects = document.querySelectorAll(".score-select");

    return [...selects].every(select => select.value !== "");

}

function initializeNavigation() {

    document.querySelector(".argument-counter").textContent =
        `${pageConfig.currentArgumentNumber}/3`;

    const previous = document.getElementById("previous-argument");
    const next = document.getElementById("next-argument");

    previous.disabled = pageConfig.previousPage === null;
    next.disabled = pageConfig.nextPage === null;

    if (pageConfig.previousPage) {

        previous.onclick = () => {
            window.location.href = pageConfig.previousPage;
        };

    }

    if (pageConfig.nextPage) {

        next.onclick = () => {

            if (!allScoresSelected()) {

                alert("Please assign a score to every rubric before continuing.");

                return;

            }

            window.location.href = pageConfig.nextPage;

        };

    }

}
initializeNavigation();

// ==================================================
// GRADING CRITERIA MODAL
// ==================================================

const modal = document.getElementById("rubric-modal");

const rubricItems = document.querySelectorAll(
    "#rubric-modal .rubric-item"
);


// --------------------------------------------------
// Helper: close all rubrics
// --------------------------------------------------

function closeAllRubrics() {

    rubricItems.forEach(item => {

        item.classList.remove("open");

        const body = item.querySelector(".rubric-body");

        if (body) {
            body.style.display = "none";
        }

    });

}


// --------------------------------------------------
// Helper: open one specific rubric
// --------------------------------------------------

function openRubric(item) {

    if (!item) {
        return;
    }

    // First close everything else
    closeAllRubrics();

    // Then open this rubric
    item.classList.add("open");

    const body = item.querySelector(".rubric-body");

    if (body) {
        body.style.display = "block";
    }

}


// --------------------------------------------------
// Open "View the full grading criteria"
// --------------------------------------------------

document.getElementById("view-rubrics-btn").onclick = () => {

    // Always start with all rubrics closed
    closeAllRubrics();

    modal.style.display = "block";
    recordInterfaceEvent(
        "criteria_open",
        "view_rubrics_btn"
    );
};


// --------------------------------------------------
// Close modal
// --------------------------------------------------

function closeRubricModal() {

    // Reset rubrics before closing
    closeAllRubrics();

    modal.style.display = "none";

    recordInterfaceEvent(
            "criteria_close",
            "rubric_modal"
        );

}


document.querySelector(".close-modal").onclick = () => {
    closeRubricModal();

};


// Click outside modal
window.onclick = e => {

    if (e.target === modal) {
        closeRubricModal();

    }

};


// Escape key
document.addEventListener("keydown", e => {

    if (e.key === "Escape") {
        closeRubricModal();
    }

});


// --------------------------------------------------
// Open/close rubric headers
// --------------------------------------------------

rubricItems.forEach(item => {

    const header = item.querySelector(".rubric-header");

    header.addEventListener("click", function () {

        const wasOpen = item.classList.contains("open");

        // Close everything
        closeAllRubrics();

        // If this wasn't already open, open it
        if (!wasOpen) {
            openRubric(item);
        }

    });

});


// --------------------------------------------------
// Links from the small grey explanations
// --------------------------------------------------

document.querySelectorAll(".rubric-link").forEach(link => {

    link.addEventListener("click", function(e) {

        e.preventDefault();
        e.stopPropagation();

        const rubricId = this.dataset.rubric;

        const item = document.getElementById(rubricId);

        if (!item) {
            return;
        }

        // Open modal
        modal.style.display = "block";

        recordInterfaceEvent(
            "criteria_open",
            `rubric_link:${rubricId}`
        );

        // Automatically open the requested rubric
        openRubric(item);

        // Scroll to it
        item.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    });

});

const search = document.getElementById("concept-search");

search.addEventListener("input", function(){

    const query = this.value.toLowerCase();

    recordInterfaceEvent(
        "concept_search",
        "concept-search"
    );

    document.querySelectorAll(".concept-item").forEach(item=>{

        item.style.display =
            item.textContent.toLowerCase().includes(query)
                ? ""
                : "none";

    });

});

const frameworkSearch = document.getElementById("framework-search");

if (frameworkSearch) {

    frameworkSearch.addEventListener("input", function () {

        const query = this.value.toLowerCase();
        recordInterfaceEvent(
            "framework_search",
            "framework-search"
        );
        document.querySelectorAll("#framework-list .concept-item").forEach(item => {

            item.style.display =
                item.textContent.toLowerCase().includes(query)
                    ? "block"
                    : "none";
        });
    });
}

//WIDTH CONTROL
const MIN_WIDTH = 1150;
const MIN_HEIGHT = 650;

function checkViewport() {

    const warningModal = document.getElementById("viewport-warning");

    if (window.innerWidth < MIN_WIDTH || window.innerHeight < MIN_HEIGHT ) {
        warningModal.style.display = "flex";
    } else {
        warningModal.style.display = "none";
    }

}

window.addEventListener("resize", checkViewport);
window.addEventListener("load", checkViewport);

//log recording
function recordInterfaceEvent(eventType, elementId = null) {

    fetch("/record_interface_event", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            participant_id: pageConfig.participantId,
            argument_id: pageConfig.currentArgument,
            event_type: eventType,
            element_id: elementId
        })
    });

}