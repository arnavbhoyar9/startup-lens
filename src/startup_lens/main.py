from dotenv import load_dotenv

load_dotenv()



from startup_lens.crew import build_crew

crew = build_crew()

result = crew.kickoff(
    inputs={"idea": """
    AI-powered personal finance assistant for college students.
    Automatically tracks spending, categorizes expenses,
    predicts future cash flow, provides budgeting advice,
    and gamifies saving through rewards and challenges.
    """ }
)

print(result)