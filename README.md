# MaxHeadroom-Tech

Enterprise-grade Data Loss Prevention scanner for code security analysis.

## Overview

MaxHeadroom-Tech is a comprehensive security tool designed to analyze internal enterprise code repositories and detect potential data leakage, sensitive information exposure, and security vulnerabilities.

## Features

- **Secret Detection**: Scans for API keys, tokens, passwords, and cryptographic keys
- **Sensitive Data Analysis**: Identifies PII, financial data, and confidential information
- **Code Exfiltration Detection**: Monitors for suspicious data transmission patterns
- **Enterprise Integration**: Connects to tenant-specific endpoints (company.hefin.net)
- **Automated Scanning**: CI/CD integration with GitHub Actions
- **Compliance Reporting**: Generates detailed security reports

## Installation

```bash
pip install maxheadroom-tech
```

## Configuration

### Tenant Connection

Configure your enterprise tenant by setting the environment variable:

```bash
export HEFIN_TENANT=yourcompany.hefin.net
export HEFIN_API_KEY=your_api_key_here
```

### Configuration File

Create `maxheadroom-config.yaml`:

```yaml
tenant:
  endpoint: "https://yourcompany.hefin.net/api/v1"
  api_key: "${HEFIN_API_KEY}"
  
scanner:
  rules_path: "./rules"
  exclude_patterns:
    - "*.test.py"
    - "node_modules/*"
  max_file_size: "10MB"
  
reporting:
  format: "json"
  output: "./reports"
```

## Usage

### Basic Scan

```bash
maxheadroom-scan --path /path/to/code --output report.json
```

### CI/CD Integration

Add to your workflow:

```yaml
- name: Run MaxHeadroom DLP Scan
  uses: MaxHeadroom-Tech/scanner@v1
  with:
    tenant: ${{ secrets.HEFIN_TENANT }}
    api_key: ${{ secrets.HEFIN_API_KEY }}
```

## Architecture

```
┌─────────────────────────────────────────┐
│         MaxHeadroom-Tech Engine         │
├─────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌────────┐ │
│  │  Secret  │  │  Data    │  │ Code   │ │
│  │ Detector │  │ Analyzer │  │ Monitor│ │
│  └──────────┘  └──────────┘  └────────┘ │
├─────────────────────────────────────────┤
│        Tenant Connector (hefin.net)     │
└─────────────────────────────────────────┘
```

## Security

All data is transmitted securely to your enterprise tenant. No data is stored externally.

## License

Proprietary - Enterprise License Only

## Support

For enterprise support, contact: support@maxheadroom-tech.hefin.net