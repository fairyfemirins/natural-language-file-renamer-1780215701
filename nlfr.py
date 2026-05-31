#!/usr/bin/env python3
"""
Natural Language File Renamer (NLFR)

A CLI tool to rename files using natural language expressions.
Examples:
  nlfr "today's date + original name" file.txt
  nlfr "lowercase + .bak" FILE.TXT
  nlfr "regex('IMG_(\d+).jpg', 'photo_\\1.jpg')" IMG_123.jpg
"""

import os
import re
import click
from datetime import datetime
from dateutil.relativedelta import relativedelta


def parse_expression(expr: str, original_name: str) -> str:
    """Parse natural language expression into a new filename."""
    # Replace "original name" with the actual filename (without extension)
    name_without_ext = os.path.splitext(original_name)[0]
    expr = expr.replace("original name", name_without_ext)
    
    # Handle dates (e.g., "today", "tomorrow", "YYYY-MM-DD")
    date_pattern = re.compile(r"\b(today|tomorrow|\d{4}-\d{2}-\d{2})\b")
    def replace_date(match):
        date_str = match.group(1)
        if date_str == "today":
            return datetime.now().strftime("%Y-%m-%d")
        elif date_str == "tomorrow":
            return (datetime.now() + relativedelta(days=1)).strftime("%Y-%m-%d")
        else:
            return date_str  # Assume valid date format
    expr = date_pattern.sub(replace_date, expr)
    
    # Handle regex transformations
    regex_pattern = re.compile(r"regex\('(.+?)',\s*'(.+?)'\)")
    def replace_regex(match):
        pattern, replacement = match.groups()
        return re.sub(pattern, replacement, original_name)
    expr = regex_pattern.sub(replace_regex, expr)
    
    # Handle case transformations
    if "lowercase" in expr:
        expr = expr.replace("lowercase", original_name.lower())
    if "uppercase" in expr:
        expr = expr.replace("uppercase", original_name.upper())
    if "titlecase" in expr:
        expr = expr.replace("titlecase", original_name.title())
    
    return expr


@click.command()
@click.argument("expression", type=str)
@click.argument("files", type=click.Path(exists=True), nargs=-1)
@click.option("--dry-run", is_flag=True, help="Show what would be renamed without actually doing it.")
@click.option("--extension", type=str, help="Override the file extension (e.g., '.txt').")
def cli(expression: str, files: list, dry_run: bool, extension: str):
    """Rename files using natural language expressions."""
    for file_path in files:
        dir_name, original_name = os.path.split(file_path)
        new_name = parse_expression(expression, original_name)
        
        # Handle extension override
        if extension:
            _, ext = os.path.splitext(new_name)
            new_name = f"{os.path.splitext(new_name)[0]}{extension}"
        
        new_path = os.path.join(dir_name, new_name)
        
        if dry_run:
            click.echo(f"[DRY RUN] {original_name} -> {new_name}")
        else:
            try:
                os.rename(file_path, new_path)
                click.echo(f"Renamed: {original_name} -> {new_name}")
            except Exception as e:
                click.echo(f"Error renaming {original_name}: {e}")


if __name__ == "__main__":
    cli()