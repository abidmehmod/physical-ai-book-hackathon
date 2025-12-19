# Implementation Plan: Physical AI & Humanoid Robotics Book

**Branch**: `001-physical-ai-book` | **Date**: 2025-12-16 | **Spec**: [D:\project2\specs\001-physical-ai-book\spec.md](file:///D:/project2/specs/001-physical-ai-book/spec.md)
**Input**: Feature specification from `/specs/001-physical-ai-book/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Create a 4-module educational book (ROS 2 → Simulation → Perception → VLA) in Docusaurus with integrated RAG chatbot that answers questions strictly from book content or user-selected text. The implementation includes content creation, RAG backend (FastAPI + Qdrant + Neon), and frontend chatbot integration using OpenAI Agents/ChatKit SDKs with strict grounding enforcement.

## Technical Context

**Language/Version**: Python 3.11 (for backend services), Markdown/MDX (for book content)
**Primary Dependencies**: Docusaurus, FastAPI, OpenAI Agents/ChatKit SDK, Qdrant, Neon Postgres
**Storage**: Markdown files for content, Qdrant Cloud for vector embeddings, Neon Serverless Postgres for metadata
**Testing**: pytest for backend services, manual validation for content accuracy
**Target Platform**: Web-based (GitHub Pages deployment) with FastAPI backend for RAG functionality
**Project Type**: Web application (Docusaurus frontend + FastAPI backend)
**Performance Goals**: <3s response time for RAG queries, 95% accuracy for grounded responses
**Constraints**: 500-900 token chunks for RAG, IEEE or APA citation style, 1,500-3,000 words per module
**Scale/Scope**: 4 modules with 3 chapters each, ~30,000 words total, supporting concurrent student access

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Based on the Physical AI & Humanoid Robotics Book Constitution:

1. **Technical Accuracy and Verifiability**: All content must cite reputable sources from robotics, AI, ROS 2, Gazebo, Isaac Sim, and academic literature with IEEE or APA citation style.
   - ✅ PASSED: Plan incorporates citation requirements and verification processes.

2. **Educational Progression and Clarity**: Content must be structured for intermediate-to-advanced students with progressive concepts from foundational to advanced implementations.
   - ✅ PASSED: Plan organizes content in 4 progressive modules from ROS 2 to VLA systems.

3. **RAG-Friendly Content Architecture**: Every section must be designed for chunkability (500-900 tokens) with clear topic boundaries and RAG Summaries.
   - ✅ PASSED: Plan includes chunking strategy and RAG Summary requirements.

4. **Code Validity and Executability**: All code samples must be tested and functional for Python, ROS 2 (rclpy), Nav2, and simulation environments.
   - ✅ PASSED: Plan includes code verification requirements.

5. **Strict Grounding and No Hallucination**: Content must serve as sole source of truth; chatbot must answer only from selected text chunks.
   - ✅ PASSED: Plan implements grounding enforcement in RAG system.

6. **Modularity and Separation of Concerns**: Chapters/modules must be modular with clear boundaries between different systems (ROS vs Gazebo vs Isaac vs VLA).
   - ✅ PASSED: Plan maintains clear separation between different technology domains.

**Post-Design Re-evaluation**: All constitution requirements continue to be satisfied after Phase 1 design work. The data models, API contracts, and project structure all align with the constitutional principles. The detailed implementation plan includes all required functionality: 4-module educational content, RAG backend with FastAPI+Qdrant+Neon, frontend chatbot integration with OpenAI Agents/ChatKit SDKs, and strict grounding enforcement with user-selected text mode.

## Project Structure

### Documentation (this feature)

```text
specs/001-physical-ai-book/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
book/
├── docs/                    # Docusaurus book content
│   ├── module-1-ros2/       # Module 1: ROS 2 content
│   │   ├── nodes-topics-services.md
│   │   ├── rclpy-bridge.md
│   │   └── urdf-basics.md
│   ├── module-2-simulation/ # Module 2: Simulation content
│   │   ├── gazebo-physics.md
│   │   ├── sensor-simulation.md
│   │   └── unity-rendering.md
│   ├── module-3-perception/ # Module 3: Perception content
│   │   ├── isaac-sim.md
│   │   ├── vslam-navigation.md
│   │   └── nav2-movement.md
│   └── module-4-vla/        # Module 4: VLA content
│       ├── whisper-voice.md
│       ├── cognitive-planning.md
│       └── capstone-autonomous.md
├── src/                     # Docusaurus custom components
│   └── components/
├── static/                  # Static assets (diagrams, images)
├── docusaurus.config.js     # Docusaurus configuration
└── package.json             # Docusaurus dependencies

backend/
├── src/
│   ├── models/              # Data models for RAG system
│   │   ├── content_chunk.py
│   │   ├── student_query.py
│   │   └── grounded_response.py
│   ├── services/            # Core services
│   │   ├── rag_service.py
│   │   ├── content_service.py
│   │   ├── grounding_service.py
│   │   └── embedding_service.py
│   ├── api/                 # API endpoints
│   │   └── v1/
│   │       ├── chat.py
│   │       ├── content.py
│   │       └── query.py
│   └── main.py              # FastAPI application entry point
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
└── requirements.txt         # Python dependencies

scripts/
└── build/
    ├── content_chunker.py   # Script to chunk content for RAG
    ├── rag_indexer.py       # Script to index content in Qdrant
    └── content_processor.py # Script to process MDX content for RAG

.history/                    # Prompt history records
└── prompts/
    └── 001-physical-ai-book/
```

**Structure Decision**: Selected web application structure with separate book (Docusaurus) and backend (FastAPI) components to maintain clear separation between static educational content and dynamic RAG functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
