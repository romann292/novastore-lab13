/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Base URL of the NestJS API used by Axios (default: "/api") */
  readonly VITE_API_URL?: string;
}

interface Window {
  /** Set by /config.js (nginx) from the VITE_API_URL env var in Docker/Railway */
  __API_URL__?: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
