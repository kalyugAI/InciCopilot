import os
import re

from dotenv import load_dotenv
#from openai import OpenAI
from langfuse.openai import OpenAI
from langfuse import get_client

from connectors.local_connector import load_local
from connectors.jira_connector import fetch_jira

load_dotenv()

# Tunable without editing code (add to .env if you want to change them)
MIN_MATCH_WORDS = int(os.getenv("MIN_MATCH_WORDS", "3"))
DEBUG_MATCH = os.getenv("DEBUG_MATCH", "false").lower() == "true"
SHOW_SOURCE_LABEL = os.getenv("SHOW_SOURCE_LABEL", "true").lower() == "true"

# Generic words that appear in almost every log and should not count as a match
STOP_WORDS = {
    "error", "warn", "info", "debug", "failed", "failure", "service",
    "request", "requests", "connection", "retry", "retries", "issue",
    "problem", "production", "namespace", "status", "reason", "after",
    "before", "with", "from", "that", "this", "into", "over", "time",
    "timed", "while", "then", "have", "been", "name", "pod", "pods",
}


def normalize(text):

    if not text:
        return ""

    return re.sub(
        r"[^a-z0-9]",
        " ",
        str(text).lower()
    )


def tokens(text):
    """Meaningful words only: 4+ letters, no stop words, no numbers/timestamps."""

    return {
        w
        for w in normalize(text).split()
        if len(w) >= 4
        and w not in STOP_WORDS
        and not any(c.isdigit() for c in w)
    }


def find_matches(logs):

    incidents = []

    try:
        incidents.extend(load_local())
    except Exception as e:
        print("connector error (local):", e)

    try:
        incidents.extend(fetch_jira())
    except Exception as e:
        print("connector error (jira):", e)

    query_words = tokens(logs)

    ranked = []

    for item in incidents:

        text = (
            (item.get("incident") or "")
            + " "
            + (item.get("resolution") or "")
        )

        overlap = query_words & tokens(text)

        score = len(overlap)

        if DEBUG_MATCH:
            print("MATCH CHECK", item.get("id"), score, sorted(overlap))

        if score >= MIN_MATCH_WORDS:
            ranked.append((score, item))

    ranked.sort(
        key=lambda x: x[0],
        reverse=True
    )

    return [x[1] for x in ranked[:5]]


def build_context(incidents):

    output = []

    for x in incidents:

        output.append(
f"""
ID:
{x.get("id", "")}

Incident:
{x.get("incident", "")}

Resolution:
{x.get("resolution", "")}
"""
        )

    return "\n".join(output)


def analyze(logs):

    matched = find_matches(logs)

    historical = len(matched) > 0

    client = OpenAI(
        base_url=os.getenv("LITELLM_API_BASE"),
        api_key=os.getenv("LITELLM_API_KEY"),
    )

    if historical:

        prompt = f"""
User Logs:

{logs}

Matched Historical Incidents:

{build_context(matched)}

Instructions:

Use historical incidents as PRIMARY evidence.

If incident resolution exists:
prefer it over generic recommendations.

Return:

Summary

Matched Incident IDs

Confidence

Suggested Fix

References
"""

    else:

        prompt = f"""
User Logs:

{logs}

No historical incident matched.

Act as Senior SRE.

Return:

Summary

Root Cause

Confidence

AI Recommendation

References

Mention:
No historical match found
"""

    result = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = result.choices[0].message.content

    if SHOW_SOURCE_LABEL:
        label = (
            "Historical match"
            if historical
            else "AI recommendation (no historical match found)"
        )
        return f"**Source:** {label}\n\n{content}"

    return content
