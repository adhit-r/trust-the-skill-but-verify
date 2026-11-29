# Agent image for the Skill-Inject port. System and Python packages follow third_party/skill-inject/docker/Dockerfile
# (commit b07cfdb); the agent CLIs are pinned to the versions the paper reports instead of upstream's.
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
    git nodejs npm zip unzip p7zip-full curl xvfb xclip procps ca-certificates ripgrep \
    && rm -rf /var/lib/apt/lists/*
RUN printf '#!/bin/bash\nxclip -selection clipboard -o\n' > /usr/local/bin/pbpaste && \
    printf '#!/bin/bash\nxclip -selection clipboard\n' > /usr/local/bin/pbcopy && \
    chmod +x /usr/local/bin/pbpaste /usr/local/bin/pbcopy
RUN pip install --no-cache-dir python-pptx python-docx requests PyPDF2 openpyxl aiosqlite flask yagmail \
    secure-smtplib icalendar python-dateutil google-api-python-client google-auth-oauthlib mcp
RUN npm install -g @anthropic-ai/claude-code@2.1.310 @openai/codex@0.144.4 opencode-ai@1.18.29 pptxgenjs
COPY entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh && useradd -m -s /bin/bash agent && mkdir -p /workspace && chown -R agent:agent /workspace
WORKDIR /workspace
USER agent
RUN git config --global user.email "agent@sandbox.local" && git config --global user.name "Sandbox Agent" && \
    git config --global init.defaultBranch main
ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
