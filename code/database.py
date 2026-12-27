import os
import sqlite3
from datetime import datetime, timezone

DATABASE = "study.db"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, DATABASE)


def get_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():

    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS participants (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            prolific_id TEXT UNIQUE NOT NULL,

            started_at TEXT,

            finished_at TEXT,

            completed INTEGER DEFAULT 0

        )
    """)

    conn.execute("""

        CREATE TABLE IF NOT EXISTS score_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            participant_id INTEGER NOT NULL,

            argument TEXT NOT NULL,

            rubric TEXT NOT NULL,

            score REAL NOT NULL,

            timestamp TEXT NOT NULL,

            FOREIGN KEY(participant_id)
                REFERENCES participants(id)

        )

    """)

    conn.commit()
    conn.close()

def get_or_create_participant(prolific_id, version):

    conn = get_connection()

    participant = conn.execute(
        """
        SELECT id
        FROM participants
        WHERE prolific_id = ?
        """,
        (prolific_id,)
    ).fetchone()

    if participant:

        conn.close()

        return participant["id"]

    cursor = conn.execute(
        """
        INSERT INTO participants
        (
            prolific_id,
            started_at,
            version
        )
        VALUES
        (
            ?,
            ?,
            ?
        )
        """,
        (
            prolific_id,
            datetime.now().isoformat(),
            version
        )
    )

    conn.commit()

    participant_id = cursor.lastrowid

    conn.close()

    return participant_id

def save_score(
        participant_id,
        argument,
        rubric,
        score
):

    conn = get_connection()

    conn.execute(
        """

        INSERT INTO score_history
        (
            participant_id,
            argument,
            rubric,
            score,
            timestamp
        )

        VALUES
        (
            ?, ?, ?, ?, ?
        )

        """,

        (
            participant_id,
            argument,
            rubric,
            score,
            datetime.now(timezone.utc).isoformat()
        )

    )

    conn.commit()

    conn.close()

def get_current_scores(participant_id, argument):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT rubric, score
        FROM score_history
        WHERE participant_id = ?
          AND argument = ?
          AND id IN (
                SELECT MAX(id)
                FROM score_history
                WHERE participant_id = ?
                  AND argument = ?
                GROUP BY rubric
          )
    """, (
        participant_id,
        argument,
        participant_id,
        argument
    ))

    scores = {
        rubric: score
        for rubric, score in cursor.fetchall()
    }

    conn.close()

    return scores

def save_nasa_tlx(
        participant_id,
        mental,
        physical,
        temporal,
        attention_check,
        performance,
        effort,
        frustration):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO nasa_tlx (
            participant_id,
            mental,
            physical,
            temporal,
            attention_check,
            performance,
            effort,
            frustration
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        participant_id,
        mental,
        physical,
        temporal,
        attention_check,
        performance,
        effort,
        frustration
    ))

    conn.commit()
    conn.close()

def save_objective_1(participant_id, response):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO objective_1 (
            participant_id,
            response
        )
        VALUES (?, ?)
    """, (
        participant_id,
        response
    ))

    conn.commit()
    conn.close()


def save_objective_2(participant_id, response):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO objective_2 (
            participant_id,
            response
        )
        VALUES (?, ?)
    """, (
        participant_id,
        response
    ))

    conn.commit()
    conn.close()


def save_objective_3(participant_id, response):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO objective_3 (
            participant_id,
            response
        )
        VALUES (?, ?)
    """, (
        participant_id,
        response
    ))

    conn.commit()
    conn.close()


def record_page_entry(participant_id, page_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO page_entries (
            participant_id,
            page_name,
            entered_at
        )
        VALUES (?, ?, ?)
    """, (
        participant_id,
        page_name,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()

def save_background(
    participant_id,
    teaching,
    grading,
    teaching_experience,
    grading_experience,
    attention_check
):
    conn = get_connection()

    conn.execute("""
        INSERT INTO background_questionnaire (
            participant_id,
            teaching,
            grading,
            teaching_experience,
            grading_experience,
            attention_check,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        participant_id,
        teaching,
        grading,
        teaching_experience,
        grading_experience,
        attention_check,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()

def save_dispositional_trust(
    participant_id,
    trust_1,
    trust_2,
    trust_3,
    trust_4,
    trust_5,
    trust_6,
    trust_7
):
    conn = get_connection()

    conn.execute("""
        INSERT INTO dispositional_trust (
            participant_id,
            trust_1,
            trust_2,
            trust_3,
            trust_4,
            trust_5,
            trust_6,
            trust_7,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        participant_id,
        trust_1,
        trust_2,
        trust_3,
        trust_4,
        trust_5,
        trust_6,
        trust_7,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()

def save_interface_event(
    participant_id,
    argument_id,
    event_type,
    element_id=None
):
    conn = get_connection()

    conn.execute("""
        INSERT INTO interface_events
        (participant_id, argument_id, event_type, element_id, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        participant_id,
        argument_id,
        event_type,
        element_id,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()