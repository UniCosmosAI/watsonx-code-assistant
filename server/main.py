"""
Main FastAPI server for the Watsonx Code Assistant backend.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import caching
from . import profiler
from . import telemetry
from . import ab_testing
from . import feature_flags
from . import doc_generator
from . import bug_detector

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Watsonx Code Assistant server is running."}

@app.post("/v1/complete")
def code_completion(payload: dict):
    """
    Endpoint for code completion.
    Demonstrates caching, profiling, and A/B testing.
    """
    # Assume a user_id is part of the payload for A/B testing and feature flags
    user_id = payload.get("user_id", "default_user")
    context = payload.get("context", "")
    indexed_context = payload.get("indexed_context", "") # Get project-wide context

    # Check if the project-wide context feature is enabled for this user
    use_project_context = feature_flags.is_feature_enabled("project_wide_context", user_id)

    if use_project_context and indexed_context:
        # Combine contexts if feature is enabled
        full_context = f"""Project-wide context:\n{indexed_context}\n\n---\n\nCurrent file context:\n{context}"""
    else:
        full_context = context

    # 1. Get A/B testing prompt variant
    variant_name, prompt_template = ab_testing.get_prompt_variant(user_id)
    final_prompt = prompt_template.format(context=full_context)

    # 2. Generate a cache key from the request (using the final prompt)
    cache_key = caching.generate_cache_key({"prompt": final_prompt})

    # 3. Check for cached response
    cached_response = caching.get_cached_response(cache_key)
    if cached_response:
        return {"source": "cache", "variant": variant_name, "project_context_used": use_project_context, "data": cached_response}

    # 4. Perform inference (with caching and profiling)
    response = profiler.perform_inference(prompt={"text": final_prompt})
    caching.set_cached_response(cache_key, response)

    return {"source": "model", "variant": variant_name, "project_context_used": use_project_context, "data": response}

@app.post("/v1/generate_docs")
def generate_docs(payload: dict):
    """
    Endpoint for generating documentation for a block of code.
    """
    code_block = payload.get("code_block", "")
    language = payload.get("language", "")
    if not code_block or not language:
        return {"error": "'code_block' and 'language' are required."}

    response = doc_generator.generate_documentation_for_block(code_block, language)
    return {"source": "model", "data": response}

@app.post("/v1/detect_bugs")
def detect_bugs(payload: dict):
    """
    Endpoint for detecting bugs in a block of code.
    """
    code_block = payload.get("code_block", "")
    language = payload.get("language", "")
    if not code_block or not language:
        return {"error": "'code_block' and 'language' are required."}

    response = bug_detector.detect_bugs_in_block(code_block, language)
    return {"source": "model", "data": response}

@app.post("/v1/telemetry")
def receive_telemetry(event: dict):
    """
    Endpoint for receiving telemetry data from clients.
    """
    result = telemetry.process_telemetry_event(event)
    return result
