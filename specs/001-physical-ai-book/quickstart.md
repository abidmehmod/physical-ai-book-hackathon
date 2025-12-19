# Quickstart Guide: Physical AI & Humanoid Robotics Book Development

## Overview
This guide provides a quick overview of how to set up and work with the Physical AI & Humanoid Robotics book project, including both the content creation and RAG chatbot functionality. The implementation includes 4 modules (ROS 2 → Simulation → Perception → VLA) with integrated RAG chatbot that answers questions strictly from book content or user-selected text.

## Prerequisites
- Node.js 18+ (for Docusaurus)
- Python 3.11+ (for backend services)
- Git
- Access to OpenAI API (for Agents/ChatKit SDK)
- Access to Neon Serverless Postgres
- Access to Qdrant Cloud

## Setting Up the Book Content (Docusaurus)

### 1. Install Dependencies
```bash
cd book
npm install
```

### 2. Start Local Development Server
```bash
npm start
```
This will start the Docusaurus development server at http://localhost:3000

### 3. Add New Content
Content is organized by modules in the `docs/` directory:
- `docs/module-1-ros2/` - ROS 2 content (Nodes/Topics/Services, rclpy bridge, URDF)
- `docs/module-2-simulation/` - Simulation content (Gazebo physics, sensor simulation, Unity rendering)
- `docs/module-3-perception/` - Perception content (Isaac Sim, VSLAM/navigation, Nav2 for bipedal)
- `docs/module-4-vla/` - VLA content (Whisper, LLM planning, capstone)

Each chapter should follow this structure:
```markdown
---
title: Chapter Title
sidebar_position: 1
---

# Chapter Title

Content goes here...

## Knowledge Summary

Brief summary of key concepts for RAG retrieval.
```

## Setting Up the RAG Backend

### 1. Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Up Environment Variables
Create a `.env` file in the backend directory:
```env
OPENAI_API_KEY=your_openai_api_key
NEON_DATABASE_URL=your_neon_database_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
```

### 3. Start the Backend Server
```bash
cd backend
uvicorn src.main:app --reload
```
This will start the FastAPI server at http://localhost:8000

## Content Creation Guidelines

### RAG-Friendly Structure
1. **Chunkable Sections**: Keep sections between 500-900 tokens
2. **Clear Headings**: Use hierarchical headings (##, ###) for navigation
3. **RAG Summary**: Each chapter must end with a "Knowledge Summary" section
4. **Citations**: Use IEEE or APA format with verifiable sources
5. **Module Organization**: Follow the 4-module structure (ROS 2 → Simulation → Perception → VLA)

### Technical Accuracy
1. **Verification**: All claims must be supported by reputable sources
2. **Code Samples**: All code must be tested and executable
3. **Progressive Learning**: Concepts should build from basic to advanced

## Working with the RAG System

### Content Processing
To process MDX content into RAG-friendly chunks:
```bash
cd scripts/build
python content_processor.py
```

### Indexing Content
To index new content into the RAG system:
```bash
cd scripts/build
python rag_indexer.py
```

### Content Chunking
To process content into chunks:
```bash
cd scripts/build
python content_chunker.py
```

### Testing the RAG API
Example API call to the main query endpoint:
```bash
curl -X POST http://localhost:8000/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the main concepts in ROS 2?",
    "selectedText": null
  }'
```

### Testing Streaming Response
Example API call for streaming response:
```bash
curl -X POST http://localhost:8000/v1/query/stream \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Explain the perception system in Isaac Sim"
  }'
```

## Frontend Integration

### Chatbot UI
The chatbot UI should be integrated into Docusaurus with:
- Sidebar integration for easy access
- Floating icon for quick access
- Support for "answer only from selected text" grounding mode
- Streaming responses with citations

## Deployment

### Deploying the Book
The book is deployed to GitHub Pages:
1. Build the site: `npm build`
2. The output is automatically deployed via GitHub Actions
3. Ensure book builds with zero errors

### Deploying the Backend
The backend should be deployed to a cloud provider that supports FastAPI applications with access to the required databases.

## Quality Assurance

### Content Review Process
1. Technical review by subject matter experts
2. Citation verification (minimum 40% academic/official sources)
3. Code sample testing in relevant environments (ROS 2, Gazebo, Isaac)
4. Cross-reference validation between modules
5. Hallucination prevention validation for RAG responses
6. Build validation to ensure zero errors

### Testing the RAG System
1. Verify grounding accuracy (responses should be based only on book content)
2. Check response times (should be under 3 seconds)
3. Validate chunk retrieval accuracy
4. Test user-selected text grounding functionality
5. Verify streaming responses work correctly
6. Ensure citations are properly included in responses