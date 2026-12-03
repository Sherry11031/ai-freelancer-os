# Windows local MVP
Install Python 3 and Ollama for Windows from their official sites. Git is optional if downloading the repository ZIP. Open PowerShell in the repository folder and run:
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\setup-windows.ps1
notepad private\leads.csv
py -3 local_agent.py --audit-only
py -3 local_agent.py
```
Only add public website URLs you are permitted to review. Respect site terms and robots rules. Redirects are deliberately not followed; enter the final URL manually. Start with a few URLs. Local SQLite results are in private/crm.sqlite3; drafts also print in the terminal. Ollama must be running locally. No API keys, paid API, email sending, hosting or deployment. No scheduled tasks installed. The MVP imports leads rather than discovering them, and audits HTML rather than rendering screenshots. Model output is untrusted draft text, never executed. DNS checks are best effort; use only trusted public URLs. Windows execution and model quality must be verified locally. Review model license before commercial use.
