from providers import gemini, groq, huggingface
from services.cache_service import get_from_cache, set_cache
import time

PROVIDERS = { 
    "gemini": gemini.generate,
    "groq": groq.generate,
    "huggingface": huggingface.generate
}

DEFAULT_MODELS = {
    "gemini": "gemini-2.5-flash-lite",
    "groq": "llama-3.1-8b-instant",
    "huggingface": "moonshotai/Kimi-K2-Instruct-0905"
}

def normalize_question(question: str) -> str:
    return " ".join(question.strip().lower().split())

async def ask_ai(question:str, provider:str, model:str): 
    last_error:str | None = None
    cached_key = f"{provider}:{model}:{normalize_question(question)}"
    cached = get_from_cache(cached_key)
    if cached: 
        print(f"[AI] provider={provider} cached=True")
        return {
            "provider": provider, 
            "response": cached,
            "fallback": False,
            "cached": True,
            "latency_ms": 0
        }

    try:
        start = time.perf_counter()

        response = PROVIDERS[provider](model, question)
        set_cache(cached_key, response)
        latency = int((time.perf_counter() - start) * 1000)
        print(f"[AI] provider={provider} fallback=False cached=False latency={latency}ms")

        return {
            "provider": provider, 
            "response": response,
            "fallback": False,
            "cached": False,
            "latency_ms": latency
        }
    except Exception as e:
        last_error = e

    for provider_name, provider_func in PROVIDERS.items():
        # if provider_name == provider:
        #     continue 
        # #worth trying the specified provider again with default model, in case the error was due to the model..
        try: 
            model_to_use = DEFAULT_MODELS[provider_name]
            start = time.perf_counter()
            response = provider_func(model_to_use, question)
            latency = int((time.perf_counter() - start) * 1000)
            cached_key = f"{provider}:{model}:{normalize_question(question)}"
            set_cache(cached_key, response)
            print(f"[AI] provider={provider_name} fallback=True cached=False latency={latency}ms")

            return {
                "provider": provider_name, 
                "response": response,
                "fallback": provider_name != provider, #need to think if diffrent model should be considered fallback or not
                "cached": False,
                "latency_ms": latency
            }

        except Exception as e:
            last_error = e
            continue

    raise Exception(f"All providers failed. last error: {last_error}")
