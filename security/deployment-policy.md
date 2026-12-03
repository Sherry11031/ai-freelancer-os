# Deployment policy

Automatic deployment is prohibited, including preview and production deployments. Agents may generate code, run local tests and prepare release artifacts, but must never trigger hosting deployments or enable Git-based automatic deployment. Every deployment must be manually initiated by the owner. Approval of code or a merge is not deployment authorization. Do not configure deployment webhooks, CI deployment jobs or automatic hosting integrations. Existing external hosting settings must be checked separately.
