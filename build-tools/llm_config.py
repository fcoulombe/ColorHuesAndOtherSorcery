#!/usr/bin/env python3
"""Optional LLM endpoint configuration for the AI-assisted steps.

The pipeline's AI touchpoints — drafting and adapting episode scripts,
translating them and producing the sentence-aligned subtitle text held
in each episode's make_subtitles.py, and QC passes over the results —
are all file-in / file-out: text goes in, text comes back, and the text
is what gets committed. Nothing in the build calls a model directly.

That is deliberate: ANY LLM can do those steps — a chat model used by
hand, a local model, or an API endpoint. This module is only a config
stub for the day a step wants to call an endpoint directly:

    CHAOS_LLM_BASE_URL   base URL of an OpenAI-style HTTP endpoint
    CHAOS_LLM_API_KEY    API key for that endpoint (if it needs one)
    CHAOS_LLM_MODEL      model name to request

When the variables are unset (the default), the pipeline runs in
MANUAL mode: the AI steps are done by pasting text into and out of
whatever model is at hand — exactly how the subtitle translations in
the make_subtitles.py files were produced. This stub adds no provider
SDK, makes no network call and adds no dependency; wiring an actual
call is left to whoever enables it.

Note the asymmetry: the narration voices are NOT pluggable this way.
They come from a proprietary TTS voice catalog reached through the
external `tts` CLI (see umbrella_record.py and CHAOS_TTS_BIN), and the
recorded audio is not stored in this repo.
"""
import os

LLM_BASE_URL = os.environ.get("CHAOS_LLM_BASE_URL")
LLM_API_KEY = os.environ.get("CHAOS_LLM_API_KEY")
LLM_MODEL = os.environ.get("CHAOS_LLM_MODEL")


def llm_configured():
    """True when an LLM endpoint is configured via the environment.

    A base URL and a model name are required; the API key is optional
    (a local model server typically needs none). When this returns
    False, the AI-assisted steps run in manual mode — see the module
    docstring.
    """
    return bool(LLM_BASE_URL and LLM_MODEL)
