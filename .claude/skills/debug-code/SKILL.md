---
name: debug-code
description: A comprehensive skill for systematically debugging code issues, identifying root causes, and implementing fixes
---

## Debug Code Skill

This skill guides the systematic approach to debugging code issues across various programming languages and frameworks.

### Core Debugging Principles

1. **Reproduce the Issue**
   - Understand the expected vs actual behavior
   - Identify steps to consistently reproduce the bug
   - Gather error messages, stack traces, and logs

2. **Isolate the Problem**
   - Narrow down the scope to specific files, functions, or modules
   - Use binary search approach to locate problematic code sections
   - Check recent changes that might have introduced the issue

3. **Analyze the Root Cause**
   - Read error messages carefully and completely
   - Examine stack traces from bottom to top
   - Check variable states and data flow
   - Review assumptions about data types, nullability, and edge cases

4. **Verify the Fix**
   - Test the fix with the original reproduction steps
   - Check for edge cases and potential side effects
   - Run existing tests to ensure no regressions
   - Consider adding new tests to prevent future occurrences

### Debugging Workflow

#### Step 1: Gather Information

- Read error messages and stack traces thoroughly
- Check logs and console output
- Review relevant code sections
- Understand the context and environment

#### Step 2: Form Hypotheses

- Based on the error message, what could be wrong?
- What are the most likely causes?
- What assumptions might be incorrect?

#### Step 3: Test Hypotheses

- Use debugging tools (breakpoints, logging, print statements)
- Inspect variable values at critical points
- Trace execution flow
- Test with different inputs

#### Step 4: Implement Fix

- Make minimal, targeted changes
- Document why the fix works
- Consider broader implications
- Refactor if necessary

#### Step 5: Validate

- Run all tests
- Test edge cases
- Verify in different environments if applicable
- Monitor for related issues

### Common Debugging Techniques

**Error Analysis**

- Read the complete error message, not just the first line
- Check line numbers and file paths in stack traces
- Look for patterns in error timing or frequency

**Code Review**

- Check for typos and syntax errors
- Verify variable scoping and lifecycle
- Look for off-by-one errors
- Validate null/undefined handling
- Check async/await and promise handling

**Data Inspection**

- Log variable values at key points
- Check data types and structures
- Verify API responses and database queries
- Inspect function arguments and return values

**Logic Verification**

- Step through conditional logic
- Verify loop boundaries and termination conditions
- Check for race conditions in concurrent code
- Validate state management

**Environment Issues**

- Verify dependencies and versions
- Check configuration files
- Review environment variables
- Validate file paths and permissions

### Language-Specific Tips

**Python**

- Use `print()` or `logging` for quick debugging
- Leverage `pdb` for interactive debugging
- Check for indentation issues
- Verify virtual environment activation

**JavaScript/TypeScript**

- Use `console.log()`, `console.error()`, `console.table()`
- Check browser developer tools or Node.js debugger
- Verify async/await usage
- Check for undefined vs null

**Java**

- Use debugger breakpoints
- Check exception stack traces carefully
- Verify classpath and dependencies
- Look for NullPointerException causes

**Other Languages**

- Use language-specific debugging tools
- Follow language best practices
- Check documentation for common pitfalls

### Red Flags to Watch For

- Uninitialized variables
- Off-by-one errors in loops
- Incorrect comparison operators (= vs ==)
- Missing error handling
- Async operation timing issues
- Resource leaks (unclosed files, connections)
- Type mismatches
- Scope issues
- Mutation of shared state

### Best Practices

1. **Stay Systematic**: Don't make random changes hoping they'll work
2. **Change One Thing**: Modify one thing at a time to understand impact
3. **Use Version Control**: Commit working code before debugging
4. **Document Findings**: Note what works and what doesn't
5. **Ask for Help**: If stuck, seek assistance with specific details
6. **Take Breaks**: Fresh perspective often reveals obvious issues
7. **Learn Patterns**: Remember common bugs for faster future debugging
