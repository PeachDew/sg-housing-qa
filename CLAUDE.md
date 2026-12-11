# Agent notes

- The owner's working agreement and skills come from github.com/PeachDew/agent-kit. In a cloud session, `.claude/hooks/session-start.sh` installs the kit and prints the agreement. If the agreement is not in your context (the session was started with several repositories, or the hook failed), clone the kit, run `./install.sh claude --all-skills`, and read its `AGENTS.md` before starting work.
- The owner writes every part of this project an interviewer could ask about. Agents explain, review and look things up; they do not write that code. Boilerplate such as Dockerfiles and CI configuration may be generated.
- While `HANDOVER.md` exists, it describes the current task.
