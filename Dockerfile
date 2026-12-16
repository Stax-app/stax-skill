FROM node:22-alpine
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --ignore-scripts --no-fund --no-audit
COPY server.js adapter.js tools.json ./
USER node
CMD ["node", "server.js"]
