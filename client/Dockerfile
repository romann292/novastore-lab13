# ---------- Stage 1: build the React app ----------
FROM node:22-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# ---------- Stage 2: serve it with nginx ----------
FROM nginx:alpine
# Defaults; the host overrides PORT and you set VITE_API_URL there.
ENV PORT=80
ENV VITE_API_URL=/api
# nginx fills in ${PORT} and ${VITE_API_URL} each time the container starts.
ENV NGINX_ENVSUBST_FILTER="^(PORT|VITE_API_URL)$"
COPY nginx.conf.template /etc/nginx/templates/default.conf.template
COPY --from=build /app/dist /usr/share/nginx/html
# Version file, so the pipeline can confirm what is live
ARG APP_VERSION=dev
RUN echo "$APP_VERSION" > /usr/share/nginx/html/version.txt
EXPOSE 80
