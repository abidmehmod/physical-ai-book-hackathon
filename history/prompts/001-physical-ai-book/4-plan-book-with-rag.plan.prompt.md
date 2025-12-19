---
id: 4
title: Plan Book with RAG Chatbot
stage: plan
date: 2025-12-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-physical-ai-book
branch: 001-physical-ai-book
user: user
command: /sp.plan
labels: [plan, physical-ai, humanoid-robotics, book, rag, chatbot, docusaurus, fastapi]
links:
  spec: D:/project2/specs/001-physical-ai-book/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-physical-ai-book/plan.md
 - specs/001-physical-ai-book/research.md
 - specs/001-physical-ai-book/data-model.md
 - specs/001-physical-ai-book/quickstart.md
 - specs/001-physical-ai-book/contracts/rag-chat-api.yaml
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
Physical AI & Humanoid Robotics — Book Plan (With RAG Chatbot)

Goal:
Create a 4-module educational book (ROS 2 → Simulation → Perception → VLA) in Docusaurus, and integrate a Retrieval-Augmented Generation (RAG) chatbot that answers questions strictly from book content or user-selected text.

Output:
Docusaurus MD/MDX, RAG-friendly structure, clear sections, and end-of-chapter RAG summaries.

----------------------------------------------------
GLOBAL STEPS
1. Create module folders + chapter files
2. Write content with clean chunking for RAG
3. Add RAG Summary at end of each chapter
4. Build and deploy book to GitHub Pages
5. Implement RAG backend (FastAPI + Qdrant + Neon)
6. Integrate frontend chatbot using OpenAI Agents/ChatKit SDKs
7. Enable "answer only from selected text" grounding mode

----------------------------------------------------
MODULE 1 — ROS 2 Fundamentals
Chapters:
1. ROS 2 Nodes/Topics/Services
2. rclpy Python Agent bridge
3. URDF for humanoid robots

Deliverables:
ROS 2 communication overview + RAG summary.

----------------------------------------------------
MODULE 2 — Digital Twin (Gazebo & Unity)
Chapters:
1. Gazebo physics (gravity, collisions)
2. Digital twin environment + sensor simulation
3. Unity rendering & interaction

Deliverables:
Simulation fundamentals + RAG summary.

----------------------------------------------------
MODULE 3 — AI-Robot Brain (NVIDIA Isaac)
Chapters:
1. Isaac Sim + synthetic data
2. Isaac ROS VSLAM/navigation pipelines
3. Nav2 for bipedal humanoids

Deliverables:
Perception → SLAM → navigation overview + RAG summary.

----------------------------------------------------
MODULE 4 — Vision-Language-Action (VLA)
Chapters:
1. Whisper voice-to-action pipeline
2. LLM cognitive planning → ROS 2 actions
3. Autonomous Humanoid capstone

Deliverables:
Complete VLA pipeline + RAG summary.

----------------------------------------------------
RAG CHATBOT IMPLEMENTATION PLAN

Backend:
- FastAPI service
- Document embeddings stored in Qdrant (Free Tier)
- Metadata + user selections stored in Neon Serverless Postgres
- OpenAI Agents/ChatKit SDKs for response generation

Steps:
1. Chunk MDX content into 500–900 token segments
2. Embed and store chunks in Qdrant
3. Build FastAPI endpoint: `/query` (handles retrieval + grounding)
4. Implement "user-selected text only" retrieval mode
5. Expose chatbot UI inside Docusaurus (sidebar + floating icon)
6. Enable streaming answers with citations

Success Criteria:
- Chatbot answers **only** from book content
- Selected-text mode strictly enforced
- FastAPI + Qdrant + Neon pipeline fully functional
- Book builds with zero errors
```

## Response snapshot

Completed comprehensive planning for the Physical AI & Humanoid Robotics book with integrated RAG chatbot. The plan includes:

- Updated implementation plan with detailed 4-module structure (ROS 2 → Simulation → Perception → VLA)
- Enhanced research document with specific module organization and frontend integration decisions
- Expanded data model with User Selection entity for selected-text grounding mode
- Updated API contract with streaming endpoints and content processing capabilities
- Revised quickstart guide with detailed instructions for all components

The implementation follows the detailed requirements with FastAPI backend, Qdrant vector storage, Neon Postgres metadata storage, and OpenAI Agents/ChatKit SDK integration. All constitutional requirements are satisfied, including technical accuracy, RAG-friendly architecture, and strict grounding enforcement.

## Outcome

- ✅ Impact: Comprehensive plan for 4-module book with RAG chatbot meeting all specified requirements
- 🧪 Tests: none
- 📁 Files: Updated plan.md, research.md, data-model.md, quickstart.md, contracts/rag-chat-api.yaml
- 🔁 Next prompts: Ready for task generation (/sp.tasks)
- 🧠 Reflection: Plan addresses all detailed requirements with proper separation of concerns and streaming capabilities

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Generate implementation tasks