<!--
Sync Impact Report:
Version change: N/A -> 1.0.0
Added sections: All principles and sections specific to Physical AI & Humanoid Robotics book project
Removed sections: Template placeholders
Modified principles: N/A (new constitution)
Templates requiring updates: N/A
Follow-up TODOs: None
-->

# Physical AI & Humanoid Robotics Book Constitution

## Core Principles

### Technical Accuracy and Verifiability
All factual claims must be supported by reputable sources from robotics, AI, ROS 2, Gazebo, Isaac Sim, and academic literature. Content must cite official technical documentation, research papers, or verified industry resources with IEEE or APA citation style. This ensures credibility and prevents hallucination in the resulting RAG system.

### Educational Progression and Clarity
Content must be structured for intermediate-to-advanced computer science, robotics, and AI engineering students. Concepts must build progressively from foundational topics (Module 1) to advanced implementations (Module 4), with clear connections between chapters. Each concept must include practical examples and code demonstrations.

### RAG-Friendly Content Architecture
Every section must be designed for chunkability and retrieval by the integrated chatbot system. Content must be self-contained within sections, with clear topic boundaries that separate ROS vs Gazebo vs Isaac vs VLA concepts. Each chapter must end with a "Knowledge Summary" optimized for RAG embeddings.

### Code Validity and Executability
All code samples must be tested and functional, specifically for Python, ROS 2 (rclpy), Nav2, and simulation environments. Code must be accompanied by proper documentation and explanations of expected outcomes. Every code block must be designed for real-world execution, not theoretical examples.

### Strict Grounding and No Hallucination
The content must serve as the sole source of truth for the RAG chatbot. All information must be grounded in the book's text without introducing external knowledge. The chatbot must answer only using information present in the selected text chunks, ensuring 100% reliability of responses.

### Modularity and Separation of Concerns
Each chapter and module must be modular enough to stand alone while contributing to the overall narrative. Different systems (ROS 2, Gazebo, Isaac Sim, VLA pipelines) must be clearly distinguished with well-defined interfaces. This enables flexible learning paths and reusable content components.

## Content Standards and Constraints

- Book length: 8-12 chapters, each 1,200-2,000 words
- Format: Docusaurus Markdown + MDX components for rich content presentation
- Deployment: Must compile without errors in Docusaurus and deploy to GitHub Pages
- Academic rigor: Minimum 40% sources from academic or official technical documentation
- Accessibility: All diagrams must include descriptive ALT-text for searchability
- Build compatibility: No build errors or warnings in Docusaurus compilation

## Development Workflow and Quality Assurance

- Content review: All chapters undergo technical review by subject matter experts
- Code verification: Every code sample must be tested in relevant environments (ROS 2, Gazebo, Isaac)
- Citation verification: All sources must be validated and accessible
- Cross-referencing: Links between related concepts must be maintained
- RAG preparation: Content must be structured for optimal retrieval and grounding
- Compliance checks: Must pass hallucination prevention validation

## RAG System Integration Requirements

- Chunk size: 500-900 token segments for optimal retrieval
- Grounding enforcement: Chatbot backend must strictly use only selected text
- Backend technology: FastAPI with OpenAI Agents/ChatKit SDK integration
- Database: Neon Serverless Postgres + Qdrant Cloud for vector storage
- Retrieval accuracy: Must achieve 100% grounding in selected text corpus

## Governance

This constitution governs all aspects of the Physical AI & Humanoid Robotics book creation process. All content, code, and structural decisions must comply with these principles. Amendments require explicit documentation of changes and their impact on existing content. All contributors must acknowledge and adhere to these standards before participating in the project.

**Version**: 1.0.0 | **Ratified**: 2025-12-16 | **Last Amended**: 2025-12-16
