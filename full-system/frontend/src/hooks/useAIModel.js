import { useEffect, useState } from "react";
import { api } from "../lib/api";

const PROVIDER = { ollama: "Ollama (on this computer)", huggingface: "Hugging Face", groq: "Groq", cerebras: "Cerebras", deepseek: "DeepSeek", openrouter: "OpenRouter", gemini: "Google Gemini" };

/** Friendly name for a model id, e.g. "openai/gpt-oss-120b" -> "GPT-OSS 120B". */
export function modelLabel(id = "") {
  const med = id.match(/medgemma(1\.5)?[:-](\d+)b/i);
  if (med) return `MedGemma${med[1] ? " 1.5" : ""} ${med[2]}B`;
  if (/llama-3\.3-70b/i.test(id)) return "Llama 3.3 70B";
  const m = id.match(/gpt-oss-(\d+)b/i);
  if (m) return `GPT-OSS ${m[1]}B`;
  if (/^gemini/i.test(id)) return id.replace(/^gemini-/i, "Gemini ").replace(/-latest$/, "").replace(/-/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
  return id.split("/").pop().replace(/:free$/, "") || "AI model";
}

let cached = null;

/** The AI model configured on the server (read from /health, which contains no secrets). */
export function useAIModel() {
  const [info, setInfo] = useState(cached);
  useEffect(() => {
    if (cached) return;
    api.get("/health").then((h) => {
      cached = { model: modelLabel(h.llm_model), provider: PROVIDER[h.llm_provider] || h.llm_provider, configured: h.ai_configured };
      setInfo(cached);
    }).catch(() => {});
  }, []);
  return info || { model: "AI model", provider: "", configured: true };
}
