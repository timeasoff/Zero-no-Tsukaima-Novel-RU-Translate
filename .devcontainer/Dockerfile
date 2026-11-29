FROM python:3.14-slim-bookworm

ARG TYPST_VERSION=0.15.1
ARG OPENCODE_VERSION=2.0.20

ENV LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    PYTHONUTF8=1 \
    PYTHONIOENCODING=utf-8 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        git \
        xz-utils \
        fonts-dejavu-core \
        fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

# pandoc (Debian bookworm слишком стар для --pdf-engine typst)
RUN set -eux; \
    arch="$(dpkg --print-architecture)"; \
    tag="$(curl -fsSL https://api.github.com/repos/jgm/pandoc/releases/latest \
           | grep -o '"tag_name": *"[^"]*"' | cut -d'"' -f4)"; \
    curl -fsSL -o /tmp/pandoc.deb \
      "https://github.com/jgm/pandoc/releases/download/${tag}/pandoc-${tag#v}-1-${arch}.deb"; \
    apt-get update; \
    apt-get install -y --no-install-recommends /tmp/pandoc.deb; \
    rm -f /tmp/pandoc.deb; \
    rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    arch="$(uname -m)"; \
    curl -fsSL "https://github.com/typst/typst/releases/download/v${TYPST_VERSION}/typst-${arch}-unknown-linux-musl.tar.xz" \
      -o /tmp/typst.tar.xz; \
    mkdir -p /tmp/typst; \
    tar -xJf /tmp/typst.tar.xz -C /tmp/typst --strip-components=1; \
    install -m 755 /tmp/typst/typst /usr/local/bin/typst; \
    rm -rf /tmp/typst /tmp/typst.tar.xz

RUN curl -fsSL https://opencode.ai/v2/install \
      | bash -s -- --version "${OPENCODE_VERSION}" --no-modify-path \
    && ln -s /root/.opencode/bin/opencode /usr/local/bin/opencode

RUN pip install pymupdf

# opencode serve как основной процесс контейнера (overrideCommand: false)
CMD ["sh", "-c", "mkdir -p /workspace/.tmp && opencode serve --hostname 0.0.0.0 --port 4096 > /workspace/.tmp/oc-serve.log 2>&1 & exec sleep infinity"]
