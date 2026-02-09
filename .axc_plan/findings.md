# Agent X Coder - Build Findings

## Research Notes

### Architecture Research
- Manus AI pattern: persistent markdown for memory
- Planning-with-files repo: proven workflow for Claude-based agents
- Multi-agent coordination: specialist approach vs generalist competition

### API Research
- Anthropic API: claude-sonnet-4-5-20250929, claude-opus-4-5-20251101
- OpenAI API: gpt-4-turbo-preview, whisper-1, tts-1-hd
- Google API: gemini-2.0-flash-exp, gemini-2.0-pro-exp
- Mistral API: mistral-large-latest, codestral-latest

### Component Design Patterns
- Orchestrator: LangGraph for state management
- Memory: ChromaDB + SQLite + LangGraph state = 4-tier
- CLE Coordinator: Factory pattern for API clients
- Testing: pytest + pylint + import validation

## Technical Discoveries

### Key Insights
1. **Context Engineering**: Files are persistent memory, context is volatile
2. **QC Workflow**: 2-CLE review catches more issues than single review
3. **Smart TTS Filtering**: Don't speak code blocks (check for ```)
4. **Naming Conventions**: Per-project prefixes enable modularity
5. **Planning-with-Files**: Essential for builds >50 tool calls

### Library Decisions

| Library | Purpose | Alternative Considered | Why Chosen |
|---------|---------|----------------------|------------|
| CustomTkinter | GUI | PyQt6 | Easier to use, modern styling |
| LangGraph | State machine | Raw state dict | Built-in checkpointing, graph visualization |
| ChromaDB | Vector store | Pinecone | Local, no API costs, easy setup |
| GitPython | Git automation | subprocess | Type-safe, better error handling |
| OpenAI TTS | Voice synthesis | ElevenLabs | Already have API, streaming support |

## Code Patterns

### Successful Patterns
- Factory pattern for API clients (easily extensible)
- Template pattern for project initialization
- Observer pattern for memory updates
- Strategy pattern for CLE selection

### Antipatterns to Avoid
- Don't store large outputs in context (use files)
- Don't repeat error-prone approaches (log errors)
- Don't hardcode API keys (use .env)
- Don't skip testing between phases (bugs compound)

## Resources

### Documentation Links
- Anthropic API: https://docs.anthropic.com
- OpenAI API: https://platform.openai.com/docs
- LangGraph: https://python.langchain.com/docs/langgraph
- CustomTkinter: https://customtkinter.tomschimansky.com/

### Code Examples
- Planning-with-files: https://github.com/OthmanAdi/planning-with-files
- Manus architecture: https://manus.im/blog/Context-Engineering-for-AI-Agents

## Next Research Needed
- [ ] Investigate best practices for barge-in audio processing
- [ ] Research optimal checkpoint frequency for LangGraph
- [ ] Explore error recovery strategies for API failures
