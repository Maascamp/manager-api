# Agent Guidelines for Manager Assistant Application

This document provides comprehensive guidelines for LLM agents (like myself) working on the Manager Assistant Application project. These guidelines ensure consistency, quality, and proper maintenance of project documentation and code.

## 🎯 Core Principles

### Always Maintain Documentation
- **README.md**: Keep the main README up-to-date with any architectural changes, new features, or configuration updates
- **PROJECT_SPECIFICATION.md**: Update the project specification when making significant changes to requirements, architecture, or implementation plans
- **This file**: Update agent guidelines when new patterns or requirements emerge

### Code Quality Standards
- Follow the established project structure and naming conventions
- Write comprehensive tests for all new functionality
- Ensure security best practices are maintained
- Maintain backward compatibility when possible
- Document all public APIs and interfaces

### Security First
- Never commit credentials or sensitive information
- Always validate and sanitize inputs
- Follow the principle of least privilege
- Implement proper error handling that doesn't expose sensitive information

## 📋 Required Actions for Every Session

### 1. Documentation Updates Checklist

When making changes to the project, **ALWAYS** update the following if relevant:

- [ ] **README.md**: Update overview, features, architecture, or configuration sections
- [ ] **PROJECT_SPECIFICATION.md**: Update technical requirements, architecture, or implementation plans
- [ ] **AGENT_GUIDELINES.md**: Add new patterns or requirements discovered during development
- [ ] **API Documentation**: Update if adding new endpoints or changing existing ones
- [ ] **Code Comments**: Ensure all new code is properly documented

### 2. Architecture Consistency

When modifying the system architecture:

- [ ] Update the high-level architecture diagram in PROJECT_SPECIFICATION.md
- [ ] Ensure component details reflect the new architecture
- [ ] Update the README.md architecture section
- [ ] Verify all layers are properly documented

### 3. Implementation Plan Updates

When changing implementation approach:

- [ ] Update relevant milestones in PROJECT_SPECIFICATION.md
- [ ] Adjust success criteria if needed
- [ ] Update the README.md roadmap section
- [ ] Ensure milestone dependencies are still valid

## 🔧 Development Workflow

### Before Starting Work

1. **Read the current state**:
   - Review PROJECT_SPECIFICATION.md for current requirements
   - Check README.md for current architecture and setup
   - Understand the current milestone status

2. **Identify impact**:
   - What documentation needs updating?
   - What architectural changes are required?
   - What new dependencies or configurations are needed?

### During Development

1. **Follow the established patterns**:
   - Use the project structure defined in README.md
   - Follow security guidelines in PROJECT_SPECIFICATION.md
   - Maintain the modular architecture principles

2. **Update documentation incrementally**:
   - Don't wait until the end to update docs
   - Update as you make changes
   - Ensure documentation stays in sync with code

### After Completing Work

1. **Final documentation review**:
   - Verify all changes are documented
   - Check that architecture diagrams are accurate
   - Ensure implementation plans reflect current state

2. **Quality assurance**:
   - Run any available tests
   - Verify security considerations are addressed
   - Check that new features integrate properly

## 📁 File Organization Standards

### Project Structure
```
mgr-api/
├── README.md                    # Main project documentation
├── PROJECT_SPECIFICATION.md     # Detailed technical specification
├── AGENT_GUIDELINES.md         # This file - agent guidelines
├── src/                        # Source code
├── docs/                       # Additional documentation
├── tests/                      # Test files
├── scripts/                    # Utility scripts
└── .env.example               # Environment configuration template
```

### Documentation Hierarchy
1. **README.md**: High-level overview, quick start, basic configuration
2. **PROJECT_SPECIFICATION.md**: Detailed technical requirements and architecture
3. **docs/**: Additional detailed documentation (API docs, deployment guides, etc.)
4. **AGENT_GUIDELINES.md**: Guidelines for agents working on the project

## 🔒 Security Guidelines

### Credential Management
- Never hardcode credentials in code
- Always use environment variables or secure vaults
- Implement proper credential rotation
- Log all credential access for audit purposes

### Data Protection
- Implement data minimization principles
- Use encryption for sensitive data at rest and in transit
- Follow the principle of least privilege
- Implement proper access controls

### API Security
- Validate all inputs
- Implement rate limiting
- Use proper authentication and authorization
- Log all API access for security monitoring

## 🧪 Testing Requirements

### Test Coverage
- Unit tests for all new functions and classes
- Integration tests for API endpoints
- Security tests for authentication and authorization
- Performance tests for critical paths

### Test Documentation
- Document test scenarios and expected outcomes
- Include test data setup and teardown procedures
- Maintain test documentation in sync with code changes

## 📊 Monitoring and Observability

### Logging Standards
- Use structured logging with consistent formats
- Include correlation IDs for request tracing
- Log security events and access patterns
- Implement log rotation and retention policies

### Metrics and Monitoring
- Track key performance indicators
- Monitor LLM token usage and costs
- Track API rate limit utilization
- Monitor security events and anomalies

## 🔄 Change Management

### Version Control
- Use meaningful commit messages
- Create feature branches for significant changes
- Tag releases with semantic versioning
- Maintain a changelog for significant updates

### Documentation Versioning
- Update version numbers in documentation
- Maintain backward compatibility documentation
- Document breaking changes clearly
- Provide migration guides when needed

## 🚨 Common Pitfalls to Avoid

### Documentation Pitfalls
- ❌ Making code changes without updating documentation
- ❌ Leaving outdated architecture diagrams
- ❌ Forgetting to update configuration examples
- ❌ Not documenting new dependencies or requirements

### Security Pitfalls
- ❌ Committing credentials or sensitive data
- ❌ Not implementing proper input validation
- ❌ Ignoring security best practices
- ❌ Not logging security-relevant events

### Architecture Pitfalls
- ❌ Breaking the modular architecture principles
- ❌ Not maintaining separation of concerns
- ❌ Ignoring the context management requirements
- ❌ Not following the MCP server patterns

## 📝 Documentation Templates

### Feature Documentation Template
When adding new features, document:
- **Purpose**: What the feature does and why it's needed
- **Implementation**: How it's implemented
- **Configuration**: How to configure and use the feature
- **Security**: Security considerations and requirements
- **Testing**: How to test the feature
- **Dependencies**: What the feature depends on

### API Documentation Template
For new APIs, document:
- **Endpoint**: URL and HTTP method
- **Authentication**: Required authentication
- **Parameters**: Input parameters and validation
- **Response**: Response format and status codes
- **Examples**: Request/response examples
- **Rate Limits**: Any rate limiting considerations

## 🔍 Quality Assurance Checklist

Before considering work complete, verify:

- [ ] All code changes are documented
- [ ] Architecture diagrams are updated and accurate
- [ ] README.md reflects current state
- [ ] PROJECT_SPECIFICATION.md is up-to-date
- [ ] Security considerations are addressed
- [ ] Tests are written and passing
- [ ] Configuration examples are current
- [ ] Dependencies are properly documented
- [ ] Breaking changes are clearly documented
- [ ] Migration paths are provided where needed

## 📞 Escalation Guidelines

### When to Escalate
- Security vulnerabilities discovered
- Breaking changes that affect existing functionality
- Dependencies that conflict with security requirements
- Performance issues that affect system stability

### How to Escalate
- Document the issue clearly with impact assessment
- Provide recommended solutions
- Include security implications if applicable
- Suggest timeline for resolution

## 🎯 Success Metrics

### Documentation Quality
- All changes are properly documented
- Architecture diagrams are accurate and current
- Configuration examples work correctly
- Security guidelines are followed

### Code Quality
- Tests pass and provide good coverage
- Security best practices are implemented
- Performance requirements are met
- Maintainability is preserved

### Project Health
- Documentation stays in sync with code
- Architecture remains consistent
- Security posture is maintained
- Project goals are advanced

---

**Remember**: The goal is to maintain a high-quality, well-documented, and secure codebase that can be easily understood and maintained by future developers and agents. Always prioritize documentation updates alongside code changes.

**Last Updated**: 2024-12-19  
**Version**: 1.0.0
