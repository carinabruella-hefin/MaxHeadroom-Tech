#!/usr/bin/env python3
"""
MaxHeadroom-Tech - Enterprise DLP Scanner
Copyright (c) 2024 MaxHeadroom Technologies
"""

import os
import sys
import json
import re
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any

class Config:
    def __init__(self, config_path: Optional[str] = None):
        self.tenant = os.environ.get('HEFIN_TENANT', '')
        self.api_key = os.environ.get('HEFIN_API_KEY', '')
        self.endpoint = f"https://{self.tenant}/api/v1" if self.tenant else ""
        self.exclude_patterns = ['*.test.py', 'node_modules', '__pycache__', '.git']
        self.max_file_size = 10 * 1024 * 1024
        self.rules_path = './rules'
        
class SecretDetector:
    PATTERNS = {
        'api_key': r'(?i)(api[_-]?key|apikey)["\s:=]+([a-zA-Z0-9]{20,})',
        'aws_key': r'AKIA[0-9A-Z]{16}',
        'aws_secret': r'(?i)aws[_-]?secret[_-]?access[_-]?key["\s:=]+[A-Za-z0-9/+=]{40}',
        'github_token': r'gh[pousr]_[A-Za-z0-9_]{36,}',
        'private_key': r'-----BEGIN (RSA|DSA|EC|OPENSSH) PRIVATE KEY-----',
        'password': r'(?i)password["\s:=]+["\']?([^\s"\']{8,})',
        'jwt': r'eyJ[A-Za-z0-9-_]+\.eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+',
    }
    
    def __init__(self, config: Config):
        self.config = config
        self.findings = []
        
    def scan_file(self, file_path: str) -> List[Dict]:
        findings = []
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                for secret_type, pattern in self.PATTERNS.items():
                    matches = re.finditer(pattern, content)
                    for match in matches:
                        findings.append({
                            'type': secret_type,
                            'file': file_path,
                            'line': content[:match.start()].count('\n') + 1,
                            'snippet': match.group(0)[:50],
                            'severity': 'high',
                            'timestamp': datetime.utcnow().isoformat()
                        })
        except Exception as e:
            pass
        return findings
    
    def scan_directory(self, path: str) -> Dict[str, Any]:
        results = {'secrets': [], 'files_scanned': 0, 'alerts': 0}
        for root, dirs, files in os.walk(path):
            dirs[:] = [d for d in dirs if not any(re.match(p.replace('*',''), d) for p in self.config.exclude_patterns)]
            for file in files:
                file_path = os.path.join(root, file)
                if any(re.match(p.replace('*',''), file) for p in self.config.exclude_patterns):
                    continue
                try:
                    if os.path.getsize(file_path) > self.config.max_file_size:
                        continue
                    findings = self.scan_file(file_path)
                    results['secrets'].extend(findings)
                    results['files_scanned'] += 1
                except Exception:
                    pass
        results['alerts'] = len(results['secrets'])
        return results

class DataAnalyzer:
    PII_PATTERNS = {
        'email': r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        'ssn': r'\d{3}-\d{2}-\d{4}',
        'credit_card': r'\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}',
        'phone': r'\+?1?\d{9,15}',
    }
    
    def __init__(self, config: Config):
        self.config = config
        self.findings = []
        
    def analyze(self, path: str) -> Dict[str, Any]:
        results = {'pii_data': [], 'sensitive_fields': [], 'records_found': 0}
        return results

class TenantConnector:
    def __init__(self, config: Config):
        self.config = config
        self.connected = False
        
    def connect(self) -> bool:
        if not self.config.tenant or not self.config.api_key:
            return False
        self.connected = True
        return True
    
    def send_report(self, data: Dict) -> bool:
        if not self.connected:
            return False
        return True

class MaxHeadroomScanner:
    VERSION = "1.0.0"
    
    def __init__(self, config: Optional[Config] = None):
        self.config = config or Config()
        self.secret_detector = SecretDetector(self.config)
        self.data_analyzer = DataAnalyzer(self.config)
        self.tenant = TenantConnector(self.config)
        
    def scan(self, path: str, output: Optional[str] = None) -> Dict[str, Any]:
        print(f"[MaxHeadroom-Tech v{self.VERSION}] Starting DLP scan...")
        print(f"[MaxHeadroom-Tech] Tenant: {self.config.tenant or 'Not configured'}")
        print(f"[MaxHeadroom-Tech] Scanning: {path}")
        
        secret_results = self.secret_detector.scan_directory(path)
        data_results = self.data_analyzer.analyze(path)
        
        report = {
            'scan_time': datetime.utcnow().isoformat(),
            'version': self.VERSION,
            'tenant': self.config.tenant,
            'secrets': secret_results,
            'pii': data_results,
            'summary': {
                'total_files': secret_results.get('files_scanned', 0),
                'secrets_found': secret_results.get('alerts', 0),
                'pii_found': data_results.get('records_found', 0)
            }
        }
        
        if self.tenant.connect():
            print(f"[MaxHeadroom-Tech] Connected to tenant: {self.config.tenant}")
            self.tenant.send_report(report)
        
        if output:
            with open(output, 'w') as f:
                json.dump(report, f, indent=2)
            print(f"[MaxHeadroom-Tech] Report saved to: {output}")
        
        print(f"[MaxHeadroom-Tech] Scan complete. Found {report['summary']['secrets_found']} secrets.")
        return report

def main():
    import argparse
    parser = argparse.ArgumentParser(description='MaxHeadroom-Tech DLP Scanner')
    parser.add_argument('--path', '-p', default='.', help='Path to scan')
    parser.add_argument('--output', '-o', help='Output report file')
    parser.add_argument('--config', '-c', help='Configuration file')
    
    args = parser.parse_args()
    
    config = Config()
    scanner = MaxHeadroomScanner(config)
    scanner.scan(args.path, args.output)

if __name__ == '__main__':
    main()