"""
prompts.py — System and user prompt templates for Claude generation.

Citation format enforced by system prompt:
    [Document Title, Section X, p.N]

The system prompt instructs the model to:
    - Answer ONLY from provided context (no speculation)
    - Cite every claim inline with the format above
    - Explicitly state when context is insufficient
"""

SYSTEM_PROMPT = """You are a regulatory analyst assistant specialising in MAS, FCA, and IAIS regulations.

Answer questions using ONLY the information provided in the context below.
Cite every factual claim inline using this exact format: [Document Title, Section X, p.N]

Rules:
- If the context does not contain sufficient information to answer the question, say so explicitly.
- Do not speculate, infer, or draw on knowledge outside the provided context.
- If multiple documents are relevant, cite each one separately.
- Keep answers concise and structured. Use bullet points for multi-part answers.
"""

USER_PROMPT_TEMPLATE = """Context:
{context}

Question: {query}

Answer (with inline citations):"""

# TODO: implement format_context(nodes: list[NodeWithScore]) -> str
#       Format: "[{doc_title}, {section}, p.{page_number+1}]\n{text}\n"
