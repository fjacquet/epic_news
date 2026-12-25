"""litellm's completion path must work under the mcp version crewai allows (<2).

litellm 1.106.0 imported `mcp.types.CacheableResult` (mcp 2.x only) on every
completion call, so every crew died at the classify step with an ImportError.
"""

import asyncio

import litellm


def test_litellm_completion_works_with_installed_mcp():
    call = {
        "model": "openai/stub",
        "messages": [{"role": "user", "content": "ping"}],
        "tools": [{"type": "function", "function": {"name": "t", "parameters": {"type": "object"}}}],
        "mock_response": "pong",
    }

    assert litellm.completion(**call).choices[0].message.content == "pong"
    assert asyncio.run(litellm.acompletion(**call)).choices[0].message.content == "pong"
