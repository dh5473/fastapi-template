FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

# ─────────────────────────────────────────────
# 빌드 인자 선언
# ─────────────────────────────────────────────
ARG VERSION
ARG OPENAI_API_KEY

# ─────────────────────────────────────────────
# 환경변수 설정
# ─────────────────────────────────────────────
ENV VERSION=$VERSION
ENV OPENAI_API_KEY=$OPENAI_API_KEY

ENV PYTHONPATH=/app

WORKDIR /app

# uv 설치
RUN apt-get update && \
    apt-get install -y curl vim && \
    curl -LsSf https://astral.sh/uv/install.sh | sh && \
    rm -rf /var/lib/apt/lists/*

# 의존성 파일 복사
COPY pyproject.toml ./

# 의존성 설치
RUN uv -vv sync --no-dev

# 애플리케이션 코드 복사
COPY . .

# 포트 노출
EXPOSE 8000

# 서버 실행
CMD ["uv", "run", "uvicorn", "src.server:app", "--host", "0.0.0.0", "--port", "8000"]
