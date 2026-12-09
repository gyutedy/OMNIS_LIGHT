# F04_MACHINA — image Remotion pour GitHub Actions / Modal.
FROM node:20-bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
      ffmpeg fontconfig fonts-dejavu-core curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY package*.json ./
RUN npm ci --no-audit --no-fund
COPY . .

ENV NODE_ENV=production
ENTRYPOINT ["npx", "remotion"]
