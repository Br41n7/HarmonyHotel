#!/usr/bin/env python
"""
Hotel Management System - Setup Verification Script
This script verifies that all required files and configurations are in place.
"""

import os
import sys
from pathlib import Path

# Color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_success(message):
    print(f"{GREEN}✓{RESET} {message}")

def print_error(message):
    print(f"{RED}✗{RESET} {message}")

def print_warning(message):
    print(f"{YELLOW}⚠{RESET} {message}")

def print_info(message):
    print(f"{BLUE}ℹ{RESET} {message}")

def check_file_exists(file_path, description):
    """Check if a file exists."""
    if Path(file_path).exists():
        print_success(f"{description}: {file_path}")
        return True
    else:
        print_error(f"{description} missing: {file_path}")
        return False

def check_directory_exists(dir_path, description):
    """Check if a directory exists."""
    if Path(dir_path).is_dir():
        print_success(f"{description}: {dir_path}")
        return True
    else:
        print_error(f"{description} missing: {dir_path}")
        return False

def main():
    print("\n" + "="*60)
    print("Hotel Management System - Setup Verification")
    print("="*60 + "\n")
    
    errors = []
    warnings = []
    
    # Check core files
    print_info("Checking core files...")
    core_files = [
        ('manage.py', 'Django management script'),
        ('requirements.txt', 'Dependencies file'),
        ('build.sh', 'Build script'),
        ('.env.example', 'Environment template'),
        ('.gitignore', 'Git ignore file'),
    ]
    
    for file_path, description in core_files:
        if not check_file_exists(file_path, description):
            errors.append(f"Missing: {file_path}")
    
    print()
    
    # Check apps
    print_info("Checking Django apps...")
    apps = ['accounts', 'rooms', 'bookings', 'payments', 'dashboard', 'config']
    
    for app in apps:
        if not check_directory_exists(app, f"{app.capitalize()} app"):
            errors.append(f"Missing app: {app}")
    
    print()
    
    # Check app files
    print_info("Checking app files...")
    app_files = [
        'models.py', 'views.py', 'urls.py', 'admin.py'
    ]
    
    for app in ['accounts', 'rooms', 'bookings', 'payments']:
        for file_name in app_files:
            file_path = f"{app}/{file_name}"
            if not Path(file_path).exists():
                warnings.append(f"Missing: {file_path}")
    
    print()
    
    # Check templates
    print_info("Checking templates...")
    template_dirs = [
        'templates/base',
        'templates/accounts',
        'templates/rooms',
        'templates/bookings',
        'templates/payments',
        'templates/dashboard',
        'templates/errors'
    ]
    
    for dir_path in template_dirs:
        if not check_directory_exists(dir_path, f"Template directory"):
            warnings.append(f"Missing template dir: {dir_path}")
    
    print()
    
    # Check static files
    print_info("Checking static files...")
    static_dirs = ['static/css', 'static/js']
    
    for dir_path in static_dirs:
        if not check_directory_exists(dir_path, f"Static directory"):
            warnings.append(f"Missing static dir: {dir_path}")
    
    print()
    
    # Check documentation
    print_info("Checking documentation...")
    docs = [
        'README.md',
        'QUICKSTART.md',
        'API_DOCUMENTATION.md',
        'DEPLOYMENT_GUIDE.md',
        'FEATURES.md',
        'PROJECT_SUMMARY.md',
        'PROJECT_INDEX.md'
    ]
    
    for doc in docs:
        if not check_file_exists(doc, f"Documentation"):
            warnings.append(f"Missing doc: {doc}")
    
    print()
    
    # Check deployment files
    print_info("Checking deployment files...")
    deployment_files = [
        ('render.yaml', 'Render configuration'),
        ('Procfile', 'Process file'),
        ('runtime.txt', 'Python version'),
    ]
    
    for file_path, description in deployment_files:
        if not check_file_exists(file_path, description):
            warnings.append(f"Missing: {file_path}")
    
    print()
    
    # Summary
    print("="*60)
    print("Verification Summary")
    print("="*60)
    
    if not errors and not warnings:
        print_success("All checks passed! ✓")
        print_info("\nNext steps:")
        print("1. Copy .env.example to .env and configure")
        print("2. Run: pip install -r requirements.txt")
        print("3. Run: python manage.py migrate")
        print("4. Run: python manage.py createsuperuser")
        print("5. Run: python manage.py runserver")
        print("\nFor detailed instructions, see QUICKSTART.md")
        return 0
    
    if errors:
        print_error(f"\n{len(errors)} critical error(s) found:")
        for error in errors:
            print(f"  - {error}")
    
    if warnings:
        print_warning(f"\n{len(warnings)} warning(s) found:")
        for warning in warnings:
            print(f"  - {warning}")
    
    print("\nPlease fix the issues above before proceeding.")
    return 1

if __name__ == '__main__':
    sys.exit(main())