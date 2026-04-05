# MaxHeadroom-Tech User Guide

## Getting Started

### 1. Initial Setup

After cloning the repository, configure your environment:

```bash
export HEFIN_TENANT="yourcompany.hefin.net"
export HEFIN_API_KEY="your_api_key"
```

### 2. Installing Dependencies

```bash
pip install -r requirements.txt
```

### 3. Running Your First Scan

```bash
python src/scanner.py --path /path/to/your/code --output report.json
```

## Configuration Options

### Tenant Configuration

The tenant connects to your company's secure endpoint at `*.hefin.net`. This is where all scan results are sent for analysis and compliance reporting.

| Environment Variable | Description | Required |
|---------------------|-------------|----------|
| `HEFIN_TENANT` | Your company domain (e.g., `acme.hefin.net`) | Yes |
| `HEFIN_API_KEY` | API authentication key | Yes |
| `HEFIN_ENDPOINT` | Full API endpoint URL | No |

### Scanner Configuration

Edit `config/scanner.yaml`:

```yaml
scanner:
  max_file_size: 10MB
  exclude_patterns:
    - "*.test.py"
    - "node_modules/*"
  rules:
    - "secrets.yaml"
    - "pii.yaml"
```

## Understanding Scan Results

### Secret Detection

The scanner identifies:
- API Keys and tokens
- AWS credentials
- GitHub tokens
- Private keys
- Database passwords
- JWT tokens

### Risk Levels

| Level | Description | Action Required |
|-------|-------------|-----------------|
| Critical | Exposed credentials | Immediate remediation |
| High | Sensitive configuration | Review within 24h |
| Medium | Potential leaks | Weekly review |
| Low | Minor exposures | Monthly review |

## CI/CD Integration

### GitHub Actions

Add to your workflow:

```yaml
- name: MaxHeadroom DLP Scan
  uses: MaxHeadroom-Tech/scanner@v1
  with:
    tenant: ${{ secrets.HEFIN_TENANT }}
    api_key: ${{ secrets.HEFIN_API_KEY }}
```

### Available Secrets

Configure these in your GitHub repository settings:

- `HEFIN_TENANT`: Your tenant domain
- `HEFIN_API_KEY`: API authentication
- `HEFIN_ENDPOINT`: Custom endpoint (optional)

## Troubleshooting

### Connection Issues

If the scanner cannot connect to your tenant:

1. Verify `HEFIN_TENANT` is set correctly (format: `company.hefin.net`)
2. Check API key is valid
3. Ensure network allows outbound connections to `*.hefin.net`

### False Positives

Add file patterns to exclude in your configuration to reduce noise.

## Support

- Email: support@maxheadroom-tech.hefin.net
- Documentation: docs.maxheadroom-tech.hefin.net
- Emergency: +1-800-MAXHEAD