from agents import Agent, Runner, trace
from connection import config
import asyncio
from dotenv import load_dotenv

load_dotenv()

# Sub Agents for Poetry Analysis
lyric_agent = Agent(
    name = 'Lyric Agent',
    instructions="You are a lyric agent. Your task is to give the description (tashreeh) of the poetry.",
)

narrative_agent = Agent(
    name = "Narrative Agent",
    instructions="You are a narrative agent. Your task is to give the description (tashreeh) of the poetry.",
    model="gpt3"
)

dramatic_agent = Agent(
    name = "Dramatic Agent",
    instructions="You are a dramatic agent. Your task is to give the description (tashreeh) of the poetry.",
)

# Triage/Orchestration Agent/Parent Agent/Manager Agent
# This agent will delegate the user query to appropriate agent...

poet_agent = Agent(
    name = "Poet Agent",
    instructions=""" 
    You are a poet agent. Your task is to take poetry as input from user analyze it
    and handoffs to the approriate agent. The analyze agent will analyze the 
    poetry and give the description (tashreeh) of the poetry.
    If the user query is not related to poetry then you will deny the user query respectfully.
       
    """,
    handoffs=[lyric_agent, narrative_agent, dramatic_agent],
   
)

async def main():
    with trace("Class 06 Poetry Analysis"):
        result = await Runner.run(
        poet_agent,
        """
        khudi ko kar buland itna
        ke har taqdeer se pehle
        khuda bande se khud pooche
        bata teri raza kya hai
        """,
            run_config=config)
        print(result.final_output)
        print("Last Agent",result.last_agent.name)
    


if __name__ == "__main__":
    asyncio.run(main())