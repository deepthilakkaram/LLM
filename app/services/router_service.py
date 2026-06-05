import time

from app.metrics import LATENCY, PROVIDER_HEALTH, PROVIDER_USAGE
from app.providers.groq_provider import call_groq
from app.providers.openrouter_provider import call_openrouter
from app.providers.huggingface_provider import call_huggingface
from app.providers.ollama_provider import call_ollama


def get_ai_response(
    prompt: str,
    allowed_providers=None
):

    providers = [
        ("groq", call_groq),
        ("openrouter", call_openrouter),
        ("huggingface", call_huggingface),
        ("ollama", call_ollama),
    ]

    # Filter providers if requested
    if allowed_providers:

        providers = [
            p
            for p in providers
            if p[0] in allowed_providers
        ]

    print("PROVIDERS TO TRY =", providers)

    for name, func in providers:

        try:

            print(f"Trying {name}")

            start = time.time()

            result = func(prompt)

            latency = int(
                (time.time() - start) * 1000
            )

            print(f"SUCCESS -> {name}")
            PROVIDER_USAGE.labels(provider=name).inc()
            PROVIDER_HEALTH.labels(provider=name).set(1)
            LATENCY.labels(provider=name).observe(latency / 1000)

            return {
                "provider": name,
                "model": name,
                "response": result,
                "prompt_tokens": len(prompt.split()),
                "completion_tokens": len(result.split()),
                "total_tokens":
                    len(prompt.split())
                    + len(result.split()),
                "latency_ms": latency
            }

        except Exception as e:

            print(
                f"{name} failed:",
                str(e)
            )
            PROVIDER_HEALTH.labels(provider=name).set(0)

    return {
        "error": "All providers failed"
    }
