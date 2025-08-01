import uuid

from autogen_core import (
    TopicId,
)

import asyncio

# Import or define runtime before using it
from autogen_core import SingleThreadedAgentRuntime
from autogen_core.models import UserMessage

from Agents.agent_team import register_agents
from agent_runtimes.single_thread_runtime import single_threaded_runtime
from constants.response_constants import UserLogin, UserTask
from constants.agent_topics import triage_agent_topic_type, user_topic_type


async def main():
    # Start the runtime.
    runtime = await single_threaded_runtime()
    runtime.start()
    print("in main")
    # Create a new session for the user.
    session_id = str(uuid.uuid4())
    await register_agents(runtime)
    await runtime.publish_message(UserLogin(), topic_id=TopicId(user_topic_type, source=session_id))

    # Run until completion.
    await runtime.stop_when_idle()

if __name__ == "__main__":
    print("Starting main")
    asyncio.run(main())
