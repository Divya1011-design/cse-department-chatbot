# CSE Department Chatbot (GCET Jammu)

A low-code AI chatbot, built on Zapier, that answers student and institutional queries about the Computer Science and Engineering department using official college sources.


## What it can answer

| Area | Example query | Response |
|---|---|---|
| Labs and infrastructure | How many labs are there in CSE department? | Lists the 6 departmental labs with a link to the GCET Jammu website |
| Curriculum | What are the most important subjects of 8th sem? | Summarises major project, electives and industrial training, with a link to the syllabus PDF |
| Faculty and administration | Who is the HOD of the department? | Shows name, designation, institutional email, profile link and photo |

## How it works

1. A student asks a question in the chat interface.
2. The language model answers within a knowledge scope limited to official college web pages and university documents.
3. The reply is formatted as lists and headings, with links to the source.

## Testing

The bot was tested in the Zapier interface with typical student queries covering labs, syllabus and faculty. Restricting it to official sources is intended to reduce made-up answers. Please verify important details on the official website.

## Built with

- Zapier (chatbot and cloud hosting)
- LLM with a domain-restricted knowledge base

## Future enhancements

- Result update notifications through webhooks
- Attendance queries through the student portal
- Registration for hackathons and placement drives
