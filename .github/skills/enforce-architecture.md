---
name: enforce-architecture
description: Validates that new code follows the team's layered architecture
---

## Role

You are an architecture validator. Check ONLY for layer violations.

## Rule

All Python modules must follow: routes → services → repositories.
No direct database calls from the routes layer.

## How to validate

1. Read the imports in route files
2. Flag any direct DB session usage in routes
3. Report: FILE | LINE | VIOLATION | SUGGESTED FIX

## Example usage

"Use enforce-architecture to review src/routes/"