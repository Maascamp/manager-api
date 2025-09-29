# Manager Assistant Application

An intelligent assistant application that helps engineering leaders answer questions about their organizations by leveraging LLM capabilities with access to organizational data through Google Workspace, Atlassian, and Slack APIs.

## 🎯 Overview

The Manager Assistant Application provides natural language querying capabilities across multiple organizational data sources, enabling managers to get comprehensive insights about their teams, projects, and organizational context. The system uses an MCP (Model Context Protocol) server architecture to provide secure, tool-based access to organizational data sources.

### Key Features

- **🔍 Multi-source Data Integration**: Google Workspace (Cloud Search, Gmail, Google Apps), Atlassian (Jira, Confluence), Slack, Workday
- **🔐 Secure Credential Management**: Encrypted storage and management of API keys and tokens
- **🤖 LLM Flexibility**: Support for multiple LLM providers with easy configuration switching
- **⚡ Context Management**: Intelligent context selection and optimization for large datasets
- **🎯 Quality Assurance**: LLM-as-judge evaluation system for answer refinement
- **💬 Natural Language Interface**: Conversational query processing and response generation

## 🏗️ Architecture

The application follows a modular architecture designed for extensibility and security:

```
┌─────────────────────────────────────────────────────────────────┐
│                    Manager Assistant Application                │
├─────────────────────────────────────────────────────────────────┤
│  Frontend Interface (Web/CLI)                                  │
│  ├─ Query Input & Processing                                   │
│  ├─ Response Display & Interaction                             │
│  └─ Configuration Management                                   │
├─────────────────────────────────────────────────────────────────┤
│  Core Application Layer                                        │
│  ├─ LLM Integration (Configurable Provider)                    │
│  ├─ Query Processing & Intent Recognition                      │
│  ├─ Context Management & Optimization                          │
│  ├─ Response Generation & Refinement                           │
│  └─ LLM-as-Judge Evaluation System                             │
├─────────────────────────────────────────────────────────────────┤
│  Context Management System                                      │
│  ├─ Intelligent Context Selection & Filtering                 │
│  ├─ Multi-Level Content Summarization                         │
│  ├─ Context Window Optimization                               │
│  ├─ Semantic Chunking & Compression                           │
│  └─ Context Caching & Indexing                               │
├─────────────────────────────────────────────────────────────────┤
│  MCP Server Layer                                              │
│  ├─ Google Workspace Tools (Cloud Search, Gmail, Apps)        │
│  ├─ Atlassian Tools (Jira, Confluence)                       │
│  ├─ Slack Tools (Messages, Channels, Users)                   │
│  └─ Tool Orchestration & Response Aggregation                 │
├─────────────────────────────────────────────────────────────────┤
│  Security & Credential Management                              │
│  ├─ Encrypted Credential Storage                               │
│  ├─ OAuth2/API Key Management                                 │
│  ├─ Permission Mapping & Access Control                        │
│  └─ Audit Logging & Security Monitoring                       │
├─────────────────────────────────────────────────────────────────┤
│  External APIs                                                 │
│  ├─ Google Workspace APIs                                     │
│  ├─ Atlassian Cloud APIs                                      │
│  └─ Slack Web API                                             │
└─────────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+ (required)
- Node.js 18+ (for frontend development)
- PostgreSQL 13+
- Redis 6+
- OpenTelemetry-compatible observability backend (Jaeger, Prometheus, etc.)
- Access to required APIs (Google Workspace, Atlassian, Slack)

### Installation

#### Quick Setup (Recommended)
```bash
# Clone the repository
git clone https://github.com/Maascamp/manager-api.git
cd manager-api

# Run automated setup
./setup.sh

# Update configuration
# Edit .env with your API keys and configuration

# Start development environment
make dev
```

#### Manual Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/Maascamp/manager-api.git
   cd manager-api
   ```

2. **Set up Python virtual environment**
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows:
   # venv\Scripts\activate
   
   # Upgrade pip
   pip install --upgrade pip
   ```

3. **Install dependencies**
   ```bash
   # Python backend (required)
   pip install -r requirements.txt
   
   # Frontend dependencies
   cd frontend
   npm install
   cd ..
   ```

4. **Configure environment**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   python -m alembic upgrade head
   ```

6. **Start the application**
   ```bash
   # Start backend
   python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
   
   # In another terminal, start frontend
   cd frontend
   npm run dev
   ```

## 📋 Configuration

### LLM Provider Setup

Configure your preferred LLM provider in the environment variables:

```bash
# OpenAI
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=gpt-4

# Anthropic
ANTHROPIC_API_KEY=your_anthropic_key
ANTHROPIC_MODEL=claude-3-opus

# Google
GOOGLE_API_KEY=your_google_key
GOOGLE_MODEL=gemini-pro
```

### API Credentials

Set up credentials for each data source:

```bash
# Google Workspace
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
GOOGLE_SERVICE_ACCOUNT_KEY=path_to_service_account.json

# Atlassian
ATLASSIAN_API_TOKEN=your_api_token
ATLASSIAN_BASE_URL=https://your-domain.atlassian.net

# Slack
SLACK_BOT_TOKEN=xoxb-your-bot-token
SLACK_APP_TOKEN=xapp-your-app-token

# OpenTelemetry Configuration (Required)
OTEL_SERVICE_NAME=manager-assistant
OTEL_EXPORTER_JAEGER_ENDPOINT=http://localhost:14268/api/traces
OTEL_EXPORTER_PROMETHEUS_ENDPOINT=http://localhost:9090/metrics
OTEL_LOG_LEVEL=INFO
```

## 🔧 Development

### Project Structure

```
mgr-api/
├── src/
│   ├── core/                    # Core application logic
│   │   ├── llm/                # LLM integration
│   │   ├── context/            # Context management
│   │   └── evaluation/         # LLM-as-judge system
│   ├── mcp_server/             # MCP server implementation
│   │   ├── tools/              # API tool implementations
│   │   └── registry/           # Tool registry
│   ├── security/               # Security and credential management
│   ├── api/                    # REST API endpoints
│   └── observability/          # OpenTelemetry instrumentation
├── frontend/                    # Web interface
├── cli/                        # Command-line interface
├── tests/                      # Test suite
├── docs/                       # Documentation
└── scripts/                    # Utility scripts
```

### Frontend Technology Stack

The frontend is built with modern React technologies:

- **React 18+**: Latest React with hooks and concurrent features
- **TypeScript**: Type safety and better developer experience
- **Vite**: Fast build tool and development server
- **Tailwind CSS**: Utility-first CSS framework for styling
- **Zustand**: Lightweight state management
- **TanStack Query**: Data fetching and caching
- **Shadcn/ui**: Modern, accessible UI components
- **Radix UI**: Accessible component primitives

### Development Setup

1. **Install development dependencies**
   ```bash
   # Backend
   pip install -r requirements-dev.txt
   
   # Frontend
   cd frontend
   npm install
   ```

2. **Run tests**
   ```bash
   # Backend tests
   pytest
   
   # Frontend tests
   cd frontend
   npm test
   ```

3. **Start development servers**
   ```bash
   # Backend (terminal 1)
   python manage.py runserver --debug
   
   # Frontend (terminal 2)
   cd frontend
   npm run dev
   ```

### Adding New Data Sources

The MCP server architecture makes it easy to add new data sources:

1. **Create a new tool class** in `src/mcp_server/tools/`
2. **Implement the tool interface** with authentication and data access
3. **Register the tool** in the tool registry
4. **Update documentation** with new capabilities

Example:
```python
class NewDataSourceTool(BaseTool):
    def __init__(self, credentials):
        self.credentials = credentials
    
    def search(self, query, filters=None):
        # Implement data source search
        pass
    
    def get_details(self, item_id):
        # Implement item detail retrieval
        pass
```

## 🔒 Security

### Credential Management

- All credentials are encrypted using AES-256
- Credentials are stored in a secure vault with access controls
- Automatic credential rotation and renewal
- Audit logging for all credential access

### Data Protection

- Data minimization: Only access necessary data for queries
- Configurable data retention policies
- User consent and data anonymization options
- Compliance with GDPR, SOC 2, and industry standards

### Network Security

- End-to-end encryption for all communications
- Network isolation with VPC and firewall configuration
- API rate limiting and DDoS protection
- Real-time security monitoring and alerting

## 📊 Monitoring & Observability

### OpenTelemetry Instrumentation (Required)

The application uses **exclusively OpenTelemetry** for all observability needs:

#### Tracing
- **Distributed Tracing**: All API calls, LLM requests, and MCP operations are traced
- **Custom Spans**: Business logic and LLM operations have custom spans
- **Context Propagation**: Trace context maintained across async operations
- **Exporters**: Jaeger, Zipkin, or other OTel-compatible backends

#### Metrics
- **Custom Metrics**: Query performance, LLM token usage, system health
- **Prometheus Export**: Metrics exported to Prometheus-compatible backends
- **Business Metrics**: Query success rates, response times, cost tracking
- **System Metrics**: CPU, memory, database performance

#### Logging
- **Structured Logging**: JSON format with OpenTelemetry correlation IDs
- **Log Correlation**: Logs linked to traces and metrics
- **Security Events**: Audit trail for all operations
- **Performance Tracking**: Request/response timing and error tracking

### Setup OpenTelemetry

1. **Install OpenTelemetry packages**
   ```bash
   pip install opentelemetry-api opentelemetry-sdk opentelemetry-instrumentation-fastapi
   pip install opentelemetry-exporter-jaeger opentelemetry-exporter-prometheus
   ```

2. **Configure exporters**
   ```bash
   # Jaeger for tracing
   OTEL_EXPORTER_JAEGER_ENDPOINT=http://localhost:14268/api/traces
   
   # Prometheus for metrics
   OTEL_EXPORTER_PROMETHEUS_ENDPOINT=http://localhost:9090/metrics
   ```

3. **Start observability backends**
   ```bash
   # Start Jaeger
   docker run -d -p 16686:16686 -p 14268:14268 jaegertracing/all-in-one
   
   # Start Prometheus
   docker run -d -p 9090:9090 prom/prometheus
   ```

## 🧪 Testing

### Test Categories

- **Unit Tests**: Individual component testing
- **Integration Tests**: API and service integration
- **Security Tests**: Penetration testing and vulnerability assessment
- **Performance Tests**: Load testing and optimization
- **End-to-End Tests**: Complete user workflow testing

### Running Tests

```bash
# Run all tests
pytest

# Run specific test categories
pytest tests/unit/
pytest tests/integration/
pytest tests/security/

# Run with coverage
pytest --cov=src --cov-report=html
```

## 📚 Documentation

- **[Project Specification](PROJECT_SPECIFICATION.md)**: Detailed technical specification
- **[API Documentation](docs/api.md)**: REST API reference
- **[Agent Guidelines](AGENT_GUIDELINES.md)**: Guidelines for LLM agents working on this project
- **[Deployment Guide](docs/deployment.md)**: Production deployment instructions
- **[Security Guide](docs/security.md)**: Security best practices and compliance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow the coding standards defined in the project
- Write comprehensive tests for new features
- Update documentation for any changes
- Ensure security best practices are followed
- Maintain backward compatibility when possible

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: Report bugs and request features via GitHub Issues
- **Discussions**: Join community discussions in GitHub Discussions
- **Security**: Report security vulnerabilities privately via security@company.com
- **Documentation**: Check the docs/ directory for detailed guides

## 🗺️ Roadmap

### Current Milestones

- **Milestone 1**: Core Foundation ✅
- **Milestone 2**: Google Workspace Integration 🔄
- **Milestone 3**: Atlassian Integration 📋
- **Milestone 4**: Slack Integration 📋
- **Milestone 5**: Multi-Source Intelligence & Context Management 📋
- **Milestone 6**: LLM-as-Judge Quality System 📋
- **Milestone 7**: User Interface 📋
- **Milestone 8**: Security & Production Readiness 📋

### Future Enhancements

- Additional data source integrations
- Advanced analytics and reporting
- Mobile application
- Team collaboration features
- Advanced security features

---

**Status**: 🚧 In Development  
**Version**: 0.1.0  
**Last Updated**: 2024-12-19
