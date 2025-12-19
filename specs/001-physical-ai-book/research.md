# Research Summary: Physical AI & Humanoid Robotics Book

## Overview
This research document addresses all technical decisions and clarifications needed for implementing the Physical AI & Humanoid Robotics book with integrated RAG chatbot, following the detailed implementation plan.

## Decision: Technology Stack Selection
**Rationale**: Selected technology stack aligns with requirements and constraints from the feature specification and constitution.

**Primary Technologies**:
- **Frontend**: Docusaurus for book content (supports MD/MDX, deployable to GitHub Pages)
- **Backend**: FastAPI for RAG chatbot API
- **Vector Database**: Qdrant Cloud (Free Tier) for content embeddings
- **Metadata Storage**: Neon Serverless Postgres for content metadata
- **AI Integration**: OpenAI Agents/ChatKit SDK for response generation
- **Content Chunking**: 500-900 token segments for optimal retrieval

**Alternatives Considered**:
- Jekyll/Hugo vs Docusaurus: Docusaurus chosen for better MDX support and plugin ecosystem
- Express.js vs FastAPI: FastAPI chosen for async support and automatic API docs
- Pinecone vs Qdrant: Qdrant chosen as it meets free tier requirements
- Supabase vs Neon: Neon chosen as specified in requirements

## Decision: Content Structure and Organization
**Rationale**: Content must follow RAG-friendly architecture and support educational progression as required by constitution and detailed implementation plan.

**Module Organization**:
- 4 modules with 3 chapters each (12 total chapters):
  - Module 1: ROS 2 Fundamentals (Nodes/Topics/Services, rclpy bridge, URDF)
  - Module 2: Digital Twin (Gazebo physics, sensor simulation, Unity rendering)
  - Module 3: AI-Robot Brain (Isaac Sim, VSLAM/navigation, Nav2 for bipedal)
  - Module 4: Vision-Language-Action (Whisper, LLM planning, capstone)
- Each chapter: 1,500-3,000 words as specified
- RAG Summary at end of each chapter (50-100 words)
- Chunk size: 500-900 tokens for optimal retrieval
- Clear boundaries between different systems (ROS vs Gazebo vs Isaac vs VLA)

**Alternatives Considered**:
- Different module organization: 4-module structure chosen to match detailed requirements
- Different chunk sizes: 500-900 tokens chosen to match constitution requirements
- Alternative summary formats: RAG Summaries chosen as specified in requirements

## Decision: RAG Implementation Strategy
**Rationale**: Implementation must ensure strict grounding and no hallucination as required by constitution.

**Approach**:
- Content chunking pipeline to split MDX content into 500-900 token segments
- Vector embedding of content chunks using OpenAI embedding models
- FastAPI endpoint `/query` for handling retrieval and grounding
- "User-selected text only" retrieval mode as specified
- Integration with OpenAI Agents/ChatKit SDKs for response generation
- Streaming answers with citations

**Alternatives Considered**:
- Different grounding strategies: Strict text grounding chosen as required
- Alternative embedding models: OpenAI embeddings chosen for compatibility with OpenAI Agents/ChatKit SDK
- Different retrieval approaches: Vector similarity chosen for effectiveness

## Decision: Frontend Integration
**Rationale**: Must provide seamless chatbot experience within Docusaurus book interface.

**Approach**:
- Chatbot UI integrated inside Docusaurus (sidebar + floating icon)
- Enable "answer only from selected text" grounding mode
- Support streaming answers with citations
- Maintain consistent user experience with book content

**Alternatives Considered**:
- Separate interface vs integrated: Integrated approach chosen for better UX
- Different UI patterns: Sidebar + floating icon chosen for accessibility

## Decision: Deployment Architecture
**Rationale**: Architecture must support GitHub Pages deployment while maintaining RAG functionality.

**Approach**:
- Static book content deployed to GitHub Pages via Docusaurus
- Separate FastAPI backend for RAG functionality (hosted separately)
- CDN caching for improved performance
- GitHub Actions for CI/CD pipeline
- Book builds with zero errors as specified

**Alternatives Considered**:
- All-in-one deployment: Rejected to maintain separation of concerns
- Different hosting options: GitHub Pages chosen for cost and integration
- Alternative CI/CD tools: GitHub Actions chosen for integration

## Decision: Content Validation Process
**Rationale**: Must ensure technical accuracy and verifiability as required by constitution.

**Process**:
- Technical review by subject matter experts for each module
- Citation verification to ensure minimum 40% academic or official documentation
- Code sample testing in relevant environments (ROS 2, Gazebo, Isaac)
- Cross-reference validation between modules
- Hallucination prevention validation for RAG responses
- Build validation to ensure zero errors

**Alternatives Considered**:
- Different review processes: Expert review chosen for technical accuracy
- Alternative validation methods: Multi-stage validation chosen for thoroughness