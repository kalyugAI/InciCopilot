# InciCopilot

**by Kalyug AI · Kalyug Rishi**

*AI-powered incident investigation and troubleshooting assistant for DevOps and SRE teams.*

InciCopilot helps engineers investigate incidents faster. Paste your logs or an incident description, and it suggests a probable root cause, checks whether a similar incident happened before, and recommends fix steps. The AI suggests; an engineer decides.

## What it does

- Analyzes logs or incident descriptions and returns a summary, probable root cause, confidence and suggested fix.
- Matches similar past incidents from your own history (`data/incidents.json`).
- Optionally searches related tickets in Jira.
- When nothing matches, gives an AI recommendation and clearly labels it as such.
- Generates a downloadable report for your post-incident review.
- Optionally traces every AI call with Langfuse (prompt, response, tokens, cost, latency).

## Quick start

Requirements: a recent Python 3, Git, and an API key for an OpenAI-compatible LLM endpoint (the example uses Google Gemini).

```bash
git clone https://github.com/kalyugAI/InciCopilot.git
cd InciCopilot
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
```

Edit `.env` with at least these values:

```ini
LITELLM_API_BASE=https://generativelanguage.googleapis.com/v1beta/openai/
LITELLM_API_KEY=<YOUR_KEY>
MODEL_NAME=<current Gemini Flash model name>
ENABLE_JIRA=false
```

Run the app:

```bash
python -m streamlit run app.py
```

It opens in your browser, usually at `http://localhost:8501`. Paste a log, or upload a log file, and click **Analyze**.

## Configuration

| Block | Required | Settings |
|---|---|---|
| LLM | Yes | `LITELLM_API_BASE`, `LITELLM_API_KEY`, `MODEL_NAME` |
| Jira | No | `ENABLE_JIRA`, `JIRA_URL`, `JIRA_USER`, `JIRA_TOKEN`, `JIRA_PROJECT` |
| Langfuse | No | `LANGFUSE_SECRET_KEY`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_BASE_URL`, `LANGFUSE_HOST` |

Any OpenAI-compatible endpoint works. To switch provider, change only the three LLM values. LLM calls may cost money, so check your provider's current pricing.

## Repository layout

```
app.py                 Streamlit user interface
core/                  Incident engine, similar-incident lookup, report generator
connectors/            Incident history sources: local file or Jira
data/incidents.json    Your historical incident knowledge
```

## Implementation Kit and guided options

The code in this repository is free to learn from. If you want to get running faster, or roll it out to a team:

| Option | What you get |
|---|---|
| **Implementation Kit** | Step-by-step installation guide (PDF), video walkthrough, sample log pack and templates. [Get the kit](YOUR_PURCHASE_LINK) |
| **Guided Setup** | A focused one-to-one session to get InciCopilot running with your LLM and Jira. Includes the Implementation Kit. [Book a session](YOUR_BOOKING_LINK) |
| **Team Implementation** | A team-specific deployment with support. Scope and price are set after a requirements review. [Book a free 15-minute assessment](YOUR_BOOKING_LINK) |

Who it is for: DevOps and SRE engineers exploring AI-powered incident management, teams evaluating AI adoption, and engineering managers who want a practical AI proof of concept.

## License and usage

This is source-available software, not open source. See [LICENSE](LICENSE) for the full terms.

- Free for personal learning, evaluation and prototyping, including a credited portfolio project ("Based on InciCopilot by Kalyug AI").
- Not permitted without written permission: selling, reselling or redistributing the code, guides or videos, or offering it as a service to others.
- Production use by a team or company needs a separate commercial license or support agreement. Please get in touch.

## Security and responsible use

- Never commit `.env`. It is listed in `.gitignore`.
- Rotate any API key or token that was ever shown on screen or committed.
- Logs can contain sensitive data such as customer details, tokens and internal hostnames. Review what you paste, especially into a hosted LLM.
- InciCopilot gives suggestions, not decisions. Review every recommendation before acting on it.
- It is a working starter, not a managed production platform. Add access control before sharing it with a team.

## Contact

Email: kalyugai.connect@gmail.com

InciCopilot™ and Kalyug AI™ are names used by [YOUR NAME OR BUSINESS NAME]. Please do not use them to market other products or services.

*InciCopilot: smarter incident investigation, faster troubleshooting.*
