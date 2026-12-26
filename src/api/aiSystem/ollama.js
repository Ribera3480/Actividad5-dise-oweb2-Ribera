import { Ollama } from "ollama/browser";
const ollama = new Ollama({ host: "http://192.168.0.15:11434" });
export function chatWithHistory(model, userMsg, history, systemMsg) {
  return ollama.chat({
    model,
    messages: [
      { role: "system", content: systemMsg },
      ...history,
      { role: "user", content: userMsg },
    ],
    stream: true,
    think: false,
  });
}

export function translateChat(model, prompt) {
  return ollama.generate({
    model,
    prompt,
    stream: false,
    think: false,
  });
}

export function chat(model, userMsg, systemMsg) {
  return ollama.chat({
    model,
    messages: [
      { role: "system", content: systemMsg },
      { role: "user", content: userMsg },
    ],
    stream: true,
    think: false,
  });
}

export function listModels() {
  return ollama.list();
}

export function abort() {
  ollama.abort();
}
