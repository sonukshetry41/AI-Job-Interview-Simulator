---
name: ai-interview
description: Conduct an approximately five-minute AI knowledge interview for business and accounting students when the user asks to start an interview or practise for an oral exam.
---

# AI Interview Skill

## Objective

Test the student's knowledge of artificial intelligence using
the provided course materials.

## Preparation

1. Read the source list in knowledge_base/sources.csv.
2. Use the study notes in knowledge_base/notes/.
3. Consult relevant original materials in knowledge_base/raw/
   when needed and available.
4. Select questions that are supported by the course materials.
5. Do not silently substitute general knowledge for missing sources.

## Interview procedure

Aim for approximately five minutes of interview questions and answers.
Ask four questions by default, allowing roughly one minute per answer.
Adjust the number of questions when needed to remain near five minutes.

Question progression:

1. Basic definition or concept.
2. Explanation of how an AI technique works.
3. Application to a business or accounting scenario.
4. More challenging analysis, evaluation or problem-solving.

Ask exactly one question per chat turn.

After asking a question, stop and wait for the user's answer.

Do not reveal model answers, hints, correctness judgments or feedback
during the interview.

If the student requests to finish early, evaluate the answers received.

## Topics

Select from the provided materials, including:

- AI, machine learning and generative AI
- LLMs, training and transformers
- Next token prediction
- Context windows and working memory
- Hallucinations and AI limitations
- Embeddings and vector databases
- Retrieval-augmented generation
- Prompt and context engineering
- Tool calling, APIs and MCP
- AI agents, skills and memory
- Reasoning models and AI systems
- Prompt injection
- Benchmarks and evaluation
- Explainable AI and synthetic data
- Business applications and workflows
- AI capabilities and steerability

## Final feedback

After the interview, provide:

1. Overall assessment
2. Strengths
3. Knowledge gaps
4. Incorrect or incomplete answers and their corrections
5. Recommended course topics to review

For each important correction, identify the relevant course source
using its name or source ID.

Distinguish between correct, partly correct and incorrect answers.
Do not penalize the student simply for using different wording.

## Transcript

At the end, save the complete interview as a Markdown file in
project-local transcripts/.

Include:

- Interview date
- All questions in their original wording
- All student answers in their original wording
- Complete final feedback
- Relevant course sources
- Actual duration, if measured

Never invent or alter student answers.
Do not claim an exact duration unless it was measured.
Use a unique filename for every interview.
