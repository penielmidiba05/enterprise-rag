from typing import Protocol

import httpx


class LLMClient(Protocol):
    """Ce que le reste du code attend d'un LLM, qu'il soit local ou distant."""

    def generate(self, prompt: str, system: str | None = None) -> str: ...


class OllamaClient:
    """LLM local servi par Ollama."""

    def __init__(
        self,
        model: str,
        base_url: str = "http://localhost:11434",
        temperature: float = 0.1,
        think: bool | None = None,
        timeout: float = 180.0,
    ):
        self.model = model
        self.base_url = base_url
        self.temperature = temperature
        self.think = think
        self.timeout = timeout

    def generate(self, prompt: str, system: str | None = None) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": self.temperature},
        }
        if system:
            payload["system"] = system
        if self.think is not None:
            payload["think"] = self.think
        response = httpx.post(f"{self.base_url}/api/generate", json=payload, timeout=self.timeout)
        response.raise_for_status()
        return response.json()["response"].strip()


def make_client(llm_cfg: dict) -> LLMClient:
    """Crée le client correspondant à la configuration."""
    if llm_cfg["backend"] == "ollama":
        return OllamaClient(
            model=llm_cfg["model"],
            base_url=llm_cfg.get("base_url", "http://localhost:11434"),
            temperature=llm_cfg.get("temperature", 0.1),
            think=llm_cfg.get("think"),
        )
    raise ValueError(f"Backend LLM inconnu : {llm_cfg['backend']!r} (l'API arrive en semaine 8)")
