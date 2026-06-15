from crewai import Crew, Process

from startup_lens.config.agents import (
    idea_interpreter,
    competitor_scout,
    feature_analyst,
    review_analyst,
    gap_analyst,
    report_writer
)

from startup_lens.config.tasks import (
    interpret_idea_task,
    find_competitors_task,
    analyze_features_task,
    analyze_reviews_task,
    identify_gaps_task,
    write_report_task
)


def build_crew():

    return Crew(
        agents=[
            idea_interpreter,
            competitor_scout,
            feature_analyst,
            review_analyst,
            gap_analyst,
            report_writer
        ],
        tasks=[
            interpret_idea_task,
            find_competitors_task,
            analyze_features_task,
            analyze_reviews_task,
            identify_gaps_task,
            write_report_task
        ],
        process=Process.sequential,
        verbose=True
    )